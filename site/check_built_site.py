"""Verify the generated site before publishing it."""

from __future__ import annotations

import asyncio
import errno
import re
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from urllib.parse import urljoin

from build_site import BUILD_ROOT, EXAM_NOTICE_URL, EXAM_SIMULATION_URL, assign_targets, load_pages
from check_deployed_figures import audit, figure_pages, report
from playwright.sync_api import Page, expect, sync_playwright

QUESTION_RE = re.compile(r"^#{2,3}[ \t]+第(\d+)题[ \t]*$", re.MULTILINE)


class PreviewHandler(SimpleHTTPRequestHandler):
    def log_message(self, format: str, *args: object) -> None:
        pass


def check_questions(browser_page: Page, base_url: str) -> int:
    pages = load_pages()
    assign_targets(pages)
    count = 0
    for exam in pages:
        if exam.subject != "comprehensive":
            continue
        url = urljoin(base_url, exam.target.removesuffix(".md") + "/")
        response = browser_page.goto(url, wait_until="domcontentloaded")
        if response is None or not response.ok:
            raise AssertionError(f"{exam.target}: page could not be loaded")
        questions = QUESTION_RE.findall(exam.body)
        events = browser_page.locator("article :is(h2, h3, details)").evaluate_all(
            r"""(elements) => elements.flatMap(element => {
                if (element.matches('details')) {
                    const answers = [...element.querySelectorAll('strong')]
                        .filter(label => /^正确答案[：:]/.test(label.textContent));
                    return [element.open || answers.length !== 1 ? 'invalid answer block' : 'answer'];
                }
                const match = /^第(\d+)题$/.exec(element.id);
                if (!match) return [];
                return [element.closest('details') ? `hidden question ${match[1]}` : match[1]];
            })"""
        )
        expected = [event for number in questions for event in (number, "answer")]
        if events != expected:
            for index, (wanted, found) in enumerate(zip(expected, events), start=1):
                if wanted != found:
                    raise AssertionError(f"{exam.target}: event {index} expected {wanted!r}, found {found!r}")
            raise AssertionError(f"{exam.target}: expected {len(expected)} question/answer events, got {len(events)}")
        pending = len(re.findall(r"^\*\*正确答案[：:][ \t]*待核\*\*[ \t]*$", exam.body, re.MULTILINE))
        notices = browser_page.locator("article .admonition.warning .admonition-title").filter(has_text="答案待核")
        expect(notices).to_have_count(pending)
        count += len(questions)
    return count


def check_home_and_search(page: Page, base_url: str) -> None:
    page.goto(base_url, wait_until="domcontentloaded")
    cards = page.locator("article .grid.cards")
    expect(cards).to_be_visible()
    if re.search(r":(?:material|octicons)-[a-z0-9-]+:", cards.inner_text()):
        raise AssertionError("home page shows unrendered icon shortcodes")
    expect(cards.get_by_role("link", name="打开真题总索引")).to_be_visible()

    page.locator(".md-search__button").click()
    dialog = page.locator("dialog")
    dialog.locator("input").fill("质量属性")
    expect(dialog.get_by_text("8.1.3 质量属性场景描述", exact=True)).to_be_visible(timeout=15000)

    page.goto(urljoin(base_url, "outline/exam-overview/"), wait_until="domcontentloaded")
    notice = page.locator("article .admonition.info")
    expect(notice.get_by_text("2022 年版大纲清洗稿", exact=True)).to_be_visible()
    expect(notice.get_by_role("link", name="中国计算机技术职业资格网")).to_have_attribute("href", EXAM_NOTICE_URL)
    expect(notice.get_by_role("link", name="官方模拟练习公告")).to_have_attribute("href", EXAM_SIMULATION_URL)


def preview_server() -> ThreadingHTTPServer:
    # Some hosts allocate ephemeral ports blocked by Chromium (e.g. 1720).
    handler = partial(PreviewHandler, directory=BUILD_ROOT / "site")
    for port in range(49152, 65536):
        try:
            return ThreadingHTTPServer(("127.0.0.1", port), handler)
        except OSError as exc:
            if exc.errno != errno.EADDRINUSE:
                raise
    raise OSError("No local preview port available")


def main() -> int:
    root = BUILD_ROOT / "site"
    if not (root / "index.html").is_file():
        raise SystemExit("Build the site before running this check.")
    with preview_server() as server:
        Thread(target=server.serve_forever, daemon=True).start()
        base_url = f"http://127.0.0.1:{server.server_port}/"
        try:
            with sync_playwright() as playwright:
                browser = playwright.chromium.launch()
                # All checks use the build artifact and must work without an external CDN.
                page = browser.new_page()
                page.route("https://**/*", lambda route: route.abort())
                check_home_and_search(page, base_url)
                count = check_questions(page, base_url)
                print(f"Verified Chinese search, exam notices and {count} individual answer blocks.", flush=True)
                browser.close()
            pages = figure_pages(base_url)
            failures = asyncio.run(audit(pages))
            print(report(pages, failures), end="")
            return int(bool(failures))
        finally:
            server.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
