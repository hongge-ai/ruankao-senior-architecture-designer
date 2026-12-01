"""Check that published textbook figures expose their SVG descriptions to assistive technology."""

from __future__ import annotations

import argparse
import asyncio
import json
import os
from collections import defaultdict
from dataclasses import dataclass
from hashlib import sha256
from html import escape
from pathlib import Path
from urllib.parse import quote, urljoin, urlsplit
from xml.etree import ElementTree

from build_site import FIGURES_PATH, ROOT, assign_targets, load_pages
from playwright.async_api import BrowserContext, Error, Response, async_playwright

SVG_DESC = "{http://www.w3.org/2000/svg}desc"
PAGE_LIMIT = 6
RETRY_DELAYS = (0, 10, 20)

# Keep the element order in sync with DOM.querySelectorAll below.
IMAGE_DETAILS = r"""async (images) => {
    const counts = new Map();
    for (const {id} of document.querySelectorAll("[id]")) {
        counts.set(id, (counts.get(id) || 0) + 1);
    }
    return await Promise.all(images.map(async (image) => {
        const refs = (image.getAttribute("aria-describedby") || "").trim().split(/\s+/).filter(Boolean);
        const linked = refs.length > 0 && new Set(refs).size === refs.length
            && refs.every(id => counts.get(id) === 1);
        const text = linked ? refs.map(id => document.getElementById(id).textContent).join(" ") : "";
        image.loading = "eager";
        const loaded = await image.decode().then(() => image.naturalWidth > 0, () => false);
        return {source: image.src.split("#", 1)[0], linked, text, loaded};
    }));
}"""


@dataclass(frozen=True)
class Figure:
    id: str
    label: str
    asset_url: str
    description: str
    svg_hash: str


def figure_pages(site_url: str) -> dict[str, list[Figure]]:
    pages = load_pages()
    assign_targets(pages)
    targets = {page.source: page.target for page in pages}
    entries = json.loads(FIGURES_PATH.read_text(encoding="utf-8"))["entries"]
    by_page: dict[str, list[Figure]] = defaultdict(list)
    for entry in entries:
        if entry["corpus"] != "textbook":
            continue
        target = targets[(ROOT / entry["file"]).resolve()]
        route = target.removesuffix("index.md") if target.endswith("/index.md") else target.removesuffix(".md") + "/"
        svg = (ROOT / entry["asset"]).read_bytes()
        desc = ElementTree.fromstring(svg).find(SVG_DESC)
        by_page[urljoin(site_url, route)].append(
            Figure(
                id=entry["id"],
                label=f"{entry['figure']} {entry['title']}",
                asset_url=urljoin(site_url, quote(entry["asset"])),
                description=" ".join("".join(desc.itertext()).split()) if desc is not None else "",
                svg_hash=sha256(svg).hexdigest(),
            )
        )
    return by_page


async def check_page(context: BrowserContext, url: str, figures: list[Figure]) -> dict[str, list[str]]:
    def page_failure(reason: str) -> dict[str, list[str]]:
        return {figure.id: [reason] for figure in figures}

    page = await context.new_page()
    assets = {figure.asset_url for figure in figures}
    responses: dict[str, Response] = {}

    def record_response(response: Response) -> None:
        if response.url in assets:
            responses[response.url] = response

    page.on("response", record_response)
    try:
        response = await page.goto(url, wait_until="domcontentloaded", timeout=25000)
        if response is None or not response.ok:
            status = f"HTTP {response.status}" if response is not None else "无响应"
            return page_failure(f"页面加载失败（{status}）")

        selector = "article img"
        images = await asyncio.wait_for(page.locator(selector).evaluate_all(IMAGE_DETAILS), timeout=20)
        cdp = await context.new_cdp_session(page)
        document = await cdp.send("DOM.getDocument")
        nodes = await cdp.send("DOM.querySelectorAll", {"nodeId": document["root"]["nodeId"], "selector": selector})
        if len(images) != len(nodes["nodeIds"]):
            return page_failure("检查期间页面图片发生变化，无法核对无障碍树")
        by_source = defaultdict(list)
        for image, node_id in zip(images, nodes["nodeIds"], strict=True):
            by_source[image["source"]].append((image, node_id))

        failures: dict[str, list[str]] = {}
        for figure in figures:
            matches = by_source[figure.asset_url]
            if len(matches) != 1:
                failures[figure.id] = [f"页面应引用一次登记的 SVG，实际引用 {len(matches)} 次"]
                continue
            image, node_id = matches[0]
            reasons = []
            asset_response = responses.get(figure.asset_url)
            if not image["loaded"]:
                status = f"（HTTP {asset_response.status}）" if asset_response is not None else ""
                reasons.append(f"SVG 图片加载或解码失败{status}")
            else:
                if asset_response is None or not asset_response.ok:
                    asset_response = await page.request.get(figure.asset_url, timeout=12000)
                if not asset_response.ok:
                    reasons.append(f"SVG 请求返回 HTTP {asset_response.status}")
                elif sha256(await asset_response.body()).hexdigest() != figure.svg_hash:
                    reasons.append("线上 SVG 与本次部署提交中的文件不同")
            if not figure.description:
                reasons.append("登记的 SVG 缺少可用的 <desc>")
            if not image["linked"]:
                reasons.append("aria-describedby 缺失，或引用的 ID 缺失、重复")
            elif " ".join(image["text"].split()) != figure.description:
                reasons.append("页面关联的描述与 SVG 的 <desc> 不一致")

            result = await cdp.send("Accessibility.getPartialAXTree", {"nodeId": node_id, "fetchRelatives": False})
            ax = result["nodes"][0]
            if ax.get("ignored") or ax.get("role", {}).get("value") != "image":
                reasons.append("Chromium 无障碍树未将该元素识别为图片")
            elif ax.get("description", {}).get("value", "") != figure.description:
                reasons.append("Chromium 无障碍树中的描述缺失或与 SVG 的 <desc> 不一致")
            if reasons:
                failures[figure.id] = reasons
        return failures
    except (Error, TimeoutError) as exc:
        detail = str(exc).partition("\n")[0] or "等待页面图片超时"
        return page_failure(f"浏览器检查未完成（{detail}）")
    finally:
        await page.close()


async def audit(pages: dict[str, list[Figure]]) -> dict[str, dict[str, list[str]]]:
    pending = list(pages)
    semaphore = asyncio.Semaphore(PAGE_LIMIT)

    async def visit(context: BrowserContext, url: str) -> dict[str, list[str]]:
        async with semaphore:
            return await check_page(context, url, pages[url])

    async with async_playwright() as playwright:
        browser = await playwright.chromium.launch()
        for delay in RETRY_DELAYS:
            await asyncio.sleep(delay)
            context = await browser.new_context(java_script_enabled=False)
            results = await asyncio.gather(*(visit(context, url) for url in pending))
            await context.close()
            failed = {url: result for url, result in zip(pending, results, strict=True) if result}
            if not failed:
                return {}
            pending = list(failed)
            print(f"{len(failed)} 个页面存在检查失败项。", flush=True)
        return failed


def table_text(value: str) -> str:
    return escape(value, quote=False).replace("|", "&#124;")


def report(pages: dict[str, list[Figure]], failures: dict[str, dict[str, list[str]]]) -> str:
    total = sum(map(len, pages.values()))
    failed = sum(map(len, failures.values()))
    lines = [
        "## 教材图表读屏描述回归检查",
        "",
        f"共检查 **{len(pages)}** 个线上页面、**{total}** 张图表。通过 **{total - failed}** 张，失败 **{failed}** 张。",
    ]
    if failed:
        lines += ["", "| 图表编号与标题 | 线上页面 | 失败原因 |", "| --- | --- | --- |"]
        for url, figures in pages.items():
            for figure in figures:
                if reasons := failures.get(url, {}).get(figure.id):
                    label = table_text(figure.label)
                    reason = "；".join(map(table_text, reasons))
                    lines.append(f"| `{figure.id}` {label} | [打开页面](<{url}>) | {reason} |")
    return "\n".join(lines) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("site_url", help="Base URL of the deployed GitHub Pages site")
    args = parser.parse_args()
    url = urlsplit(args.site_url)
    if url.scheme not in ("http", "https") or not url.netloc or url.query or url.fragment:
        parser.error("site_url must be an HTTP(S) site URL without a query or fragment")
    pages = figure_pages(args.site_url.rstrip("/") + "/")
    if not pages:
        raise SystemExit("图表登记簿未提供可检查的教材图表。")
    print(f"开始检查 {len(pages)} 个线上教材页面。", flush=True)
    failures = asyncio.run(audit(pages))
    summary = report(pages, failures)
    print(summary, end="")
    if summary_path := os.environ.get("GITHUB_STEP_SUMMARY"):
        with Path(summary_path).open("a", encoding="utf-8") as destination:
            destination.write(summary)
    return int(bool(failures))


if __name__ == "__main__":
    raise SystemExit(main())
