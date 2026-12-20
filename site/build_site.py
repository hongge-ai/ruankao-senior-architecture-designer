#!/usr/bin/env python3
"""Generate the Markdown source tree for the Zensical GitHub Pages site.

`content/` stays the single source of truth. This script only copies it into a
throw-away tree under `tmp/site/`, rewrites repository-relative links for the
web (site pages stay on the site, sources/verification/catalog open on GitHub),
folds comprehensive-exam answers behind a details block, attaches SVG descriptions
to their images, and emits the MkDocs-compatible configuration plus navigation.

The output is never committed; CI builds it and hands the HTML to GitHub Pages.
"""

from __future__ import annotations

import json
import os
import posixpath
import re
import shutil
import subprocess
from dataclasses import dataclass
from html import escape
from pathlib import Path
from urllib.parse import quote, unquote
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
CONTENT_ROOT = ROOT / "content"
ASSETS_ROOT = ROOT / "assets"
SITE_ROOT = ROOT / "site"
CATALOG_PATH = ROOT / "catalog" / "corpora.json"
FIGURES_PATH = ROOT / "catalog" / "figures.json"
BUILD_ROOT = ROOT / "tmp" / "site"
DOCS_ROOT = BUILD_ROOT / "docs"
CONFIG_PATH = BUILD_ROOT / "mkdocs.yml"

BRANCH = "main"
SITE_TITLE = "系统架构设计师备考知识库"
SITE_DESCRIPTION = "非官方、可检索的系统架构设计师学习资料站：教材清洗稿、考试大纲、历年真题与核心考点精要。"

SESSION_LABELS = {"h1": "上半年", "h2": "下半年"}
SUBJECT_LABELS = {"comprehensive": "综合知识", "case-analysis": "案例分析", "essay": "论文"}
SUBJECT_RANK = {"comprehensive": 0, "case-analysis": 1, "essay": 2}
SESSION_RANK = {"h1": 0, "h2": 1}
KIND_RANK = {"exam": 0, "exam-variant": 1}

LINK_RE = re.compile(r'(!?)\[([^\]]*)\]\(\s*(?:<([^>]+)>|([^()]*(?:\([^()]*\)[^()]*)*))\s*(?:"([^"]*)")?\s*\)')
ANSWER_RE = re.compile(r"^\*\*正确答案[：:]")
ANSWER_BOUNDARY_RE = re.compile(r"^(?:##[ \t]|###[ \t]+第\d+题[ \t]*$)")

EXAM_NOTICE_URL = "https://www.ruankao.org.cn/"
EXAM_SIMULATION_URL = "https://www.miiteec.org.cn/news_details?code=17900922GJ1X1C00"

WARNINGS: list[str] = []


@dataclass
class Page:
    source: Path
    meta: dict[str, str]
    meta_lines: list[str]
    body: str
    corpus: str
    kind: str
    slug: str
    title: str
    page_id: str
    order: int | None
    parent: str | None
    year: int | None
    session: str | None
    subject: str | None
    target: str = ""


@dataclass
class SiteInfo:
    chapters: int = 0
    sections: int = 0
    exams: int = 0
    exam_variants: int = 0
    guides: int = 0
    outline_parts: int = 0
    figures: int = 0
    first_year: int = 0
    last_year: int = 0
    updated_at: str = ""


def to_int(value: str | None) -> int | None:
    if value is None or value == "":
        return None
    try:
        return int(value)
    except ValueError:
        return None


def split_front_matter(text: str) -> tuple[dict[str, str], list[str], str]:
    """Split the flat YAML front matter that the validator enforces.

    The repository deliberately keeps front matter flat (``key: value``), so a
    small parser is enough and keeps this script dependency-free.
    """
    if not text.startswith("---"):
        return {}, [], text
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}, [], text
    end = None
    for index in range(1, len(lines)):
        if lines[index].strip() == "---":
            end = index
            break
    if end is None:
        return {}, [], text
    meta: dict[str, str] = {}
    for line in lines[1:end]:
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if len(value) >= 2 and value[0] == '"' and value[-1] == '"':
            value = value[1:-1]
        meta[key] = value
    body = "\n".join(lines[end + 1 :])
    if body.startswith("\n"):
        body = body[1:]
    return meta, lines[1:end], body


def load_pages() -> list[Page]:
    pages: list[Page] = []
    for path in sorted(CONTENT_ROOT.rglob("*.md")):
        text = path.read_text(encoding="utf-8-sig")
        meta, meta_lines, body = split_front_matter(text)
        if not meta:
            raise SystemExit(f"missing front matter: {path.relative_to(ROOT)}")
        pages.append(
            Page(
                source=path.resolve(),
                meta=meta,
                meta_lines=meta_lines,
                body=body,
                corpus=meta.get("corpus", ""),
                kind=meta.get("kind", ""),
                slug=meta.get("slug", ""),
                title=meta.get("title", ""),
                page_id=meta.get("id", ""),
                order=to_int(meta.get("order")),
                parent=meta.get("parent") or None,
                year=to_int(meta.get("year")),
                session=meta.get("session") or None,
                subject=meta.get("subject") or None,
            )
        )
    return pages


def assign_targets(pages: list[Page]) -> None:
    by_id = {page.page_id: page for page in pages}
    for page in pages:
        if page.corpus == "root":
            page.target = "repository.md"
        elif page.corpus == "outline":
            page.target = "outline/index.md" if page.kind == "index" else f"outline/{page.slug}.md"
        elif page.corpus == "textbook":
            if page.kind == "index":
                page.target = "textbook/index.md"
            elif page.kind == "chapter":
                page.target = f"textbook/{page.slug}/index.md"
            elif page.kind == "section":
                parent = by_id.get(page.parent or "")
                if parent is None:
                    raise SystemExit(f"section without a known parent: {page.source}")
                page.target = f"textbook/{parent.slug}/{page.slug}.md"
            else:
                page.target = f"textbook/{page.slug}.md"
        elif page.corpus == "exams":
            page.target = f"exams/{page.slug}.md"
        elif page.corpus == "study":
            page.target = f"study/{page.slug}.md"
        else:
            raise SystemExit(f"unknown corpus {page.corpus!r}: {page.source}")

    seen: dict[str, Path] = {}
    for page in pages:
        if page.target in seen:
            raise SystemExit(f"duplicate site target {page.target}: {page.source} and {seen[page.target]}")
        seen[page.target] = page.source


def relative_docs(current: str, dest: str) -> str:
    base = posixpath.dirname(current) or "."
    return posixpath.relpath(dest, base)


def repository_slug() -> str:
    """owner/repo used for links and the Pages URL.

    GitHub Actions sets GITHUB_REPOSITORY to the repository that actually runs
    the deployment, which is more reliable than a contributor's local remote
    (a fork or a mirror would otherwise leak into canonical URLs).
    """
    from_env = os.environ.get("GITHUB_REPOSITORY", "").strip()
    if re.fullmatch(r"[^/]+/[^/]+", from_env):
        return from_env
    try:
        completed = subprocess.run(
            ["git", "-C", str(ROOT), "remote", "get-url", "origin"],
            capture_output=True,
            text=True,
            check=True,
        )
        url = completed.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return "hongge-ai/ruankao-senior-architecture-designer"
    match = re.search(r"github\.com[:/](?P<owner>[^/]+)/(?P<repo>[^/]+?)(?:\.git)?$", url)
    if not match:
        return "hongge-ai/ruankao-senior-architecture-designer"
    return f"{match.group('owner')}/{match.group('repo')}"


def repo_url() -> str:
    return f"https://github.com/{repository_slug()}"


def github_link(repo: str, path: Path, is_dir: bool) -> str | None:
    try:
        relative = path.relative_to(ROOT).as_posix()
    except ValueError:
        return None
    kind = "tree" if is_dir else "blob"
    return f"{repo}/{kind}/{BRANCH}/{quote(relative, safe='/')}"


def rewrite_links(body: str, page: Page, mapping: dict[Path, str], repo: str) -> str:
    assets_root = ASSETS_ROOT.resolve()
    descriptions: dict[Path, tuple[str, str]] = {}

    def replace(match: re.Match[str]) -> str:
        bang, label, angle, plain, title = match.groups()
        raw = angle if angle is not None else plain
        if raw is None:
            return match.group(0)
        if raw.startswith(("http://", "https://", "mailto:", "tel:", "#")):
            return match.group(0)
        path_part, separator, fragment = raw.partition("#")
        path_part = path_part.strip()
        if not path_part:
            return match.group(0)
        anchor = f"#{fragment}" if separator else ""
        title_part = f' "{title}"' if title else ""
        resolved = (page.source.parent / unquote(path_part)).resolve()

        dest = mapping.get(resolved)
        if dest is None and resolved.is_dir():
            dest = mapping.get((resolved / "INDEX.md").resolve())
        if dest is not None:
            return f"{bang}[{label}]({relative_docs(page.target, dest)}{anchor}{title_part})"

        if resolved == assets_root or assets_root in resolved.parents:
            if resolved.is_file():
                dest = "assets/" + resolved.relative_to(assets_root).as_posix()
                link = f"{bang}[{label}]({relative_docs(page.target, dest)}{anchor}{title_part})"
                if bang and resolved.suffix.lower() == ".svg":
                    if resolved not in descriptions:
                        desc = ElementTree.parse(resolved).find("{http://www.w3.org/2000/svg}desc")
                        description = " ".join("".join(desc.itertext()).split()) if desc is not None else ""
                        desc_id = f"kb-figure-description-{len(descriptions) + 1}"
                        descriptions[resolved] = (desc_id, description)
                    desc_id, description = descriptions[resolved]
                    if description:
                        return f'{link}{{aria-describedby="{desc_id}"}}'
                return link

        link = github_link(repo, resolved, resolved.is_dir())
        if link is not None:
            return f"{bang}[{label}]({link}{anchor})"

        WARNINGS.append(f"{page.source.relative_to(ROOT)}: unresolved link {raw}")
        return match.group(0)

    rewritten = LINK_RE.sub(replace, body)
    # A referenced hidden element supplies the description without adding a second caption.
    description_blocks = [
        f'<div id="{desc_id}" hidden data-search-exclude="true">{escape(description)}</div>'
        for desc_id, description in descriptions.values()
        if description
    ]
    return "\n\n".join([rewritten, *description_blocks])


def insert_after_h1(body: str, snippet: str) -> str:
    lines = body.splitlines()
    for index, line in enumerate(lines):
        if line.startswith("# "):
            lines[index + 1 : index + 1] = ["", snippet]
            return "\n".join(lines) + "\n"
    return snippet + "\n\n" + body


def fold_answers(body: str) -> str:
    """Fold one answer and its analysis, leaving the next question visible."""
    lines = body.splitlines()
    output: list[str] = []
    index = 0
    while index < len(lines):
        if not ANSWER_RE.match(lines[index]):
            output.append(lines[index])
            index += 1
            continue
        block: list[str] = []
        cursor = index
        while cursor < len(lines):
            current = lines[cursor]
            if current.strip() == "---" or ANSWER_BOUNDARY_RE.match(current):
                break
            block.append(current)
            cursor += 1
        while block and not block[-1].strip():
            block.pop()
        if re.fullmatch(r"\*\*正确答案[：:][ \t]*待核\*\*[ \t]*", block[0]):
            output.extend(['!!! warning "答案待核"', "", "    本题可练习辨析，自测计分时请跳过。", ""])
        output.append('??? success "查看答案与解析"')
        output.append("")
        for item in block:
            output.append(f"    {item}" if item.strip() else "")
        output.append("")
        index = cursor
    return "\n".join(output) + "\n"


def page_notice(page: Page) -> str | None:
    if page.corpus == "outline":
        return (
            '!!! info "2022 年版大纲清洗稿"\n\n'
            "    本页保留原书内容。2026 年下半年采用机考，综合知识与案例分析连考，共 240 分钟。"
            f"当期批次、时长及作答规则请查[中国计算机技术职业资格网]({EXAM_NOTICE_URL})，"
            f"机考界面可参考[官方模拟练习公告]({EXAM_SIMULATION_URL})。"
        )
    if page.corpus == "textbook" and page.meta.get("source_pages"):
        return (
            f'<p class="kb-meta">教材印刷页 {page.meta["source_pages"]} · 非官方清洗稿，OCR 与人工整理可能留有错漏</p>'
        )
    if page.corpus == "exams":
        lines = [
            '!!! warning "回忆版 · 非官方答案"',
            "",
            "    本卷来自回忆版清洗稿，答案与解析可能与其他版本冲突，不构成官方答案，也不代表命题机构立场。",
        ]
        if page.subject == "comprehensive":
            lines += [
                "",
                '!!! tip "先独立作答"',
                "",
                "    每题的答案与解析默认折叠，点击「查看答案与解析」展开。",
            ]
        return "\n".join(lines)
    if page.corpus == "study":
        return "\n".join(
            [
                '!!! note "AI 辅助学习资料"',
                "",
                "    本篇为 AI 辅助整理的非官方学习资料；示例、口诀与自测为教学归纳，不是真题或官方答案。",
            ]
        )
    return None


def render_page(page: Page, mapping: dict[Path, str], repo: str) -> str:
    body = page.body
    notice = page_notice(page)
    if notice:
        body = insert_after_h1(body, notice)
    if page.corpus == "exams" and page.subject == "comprehensive":
        body = fold_answers(body)
    body = rewrite_links(body, page, mapping, repo)
    header = "---\n" + "\n".join(page.meta_lines) + "\n---\n"
    return header + body


def write_page(page: Page, content: str) -> None:
    dest = DOCS_ROOT / page.target
    dest.parent.mkdir(parents=True, exist_ok=True)
    with dest.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(content)


def load_catalog() -> tuple[dict[str, dict], dict]:
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8"))
    corpora = {entry["id"]: entry for entry in catalog["corpora"]}
    return corpora, catalog


def collect_info(pages: list[Page], corpora: dict[str, dict]) -> SiteInfo:
    info = SiteInfo()
    info.chapters = int(corpora["textbook"]["expected_documents"]["chapter"])
    info.sections = int(corpora["textbook"]["expected_documents"]["section"])
    info.outline_parts = int(corpora["outline"]["expected_documents"]["chapter"])
    info.guides = int(corpora["study"]["expected_documents"]["guide"])
    info.exams = int(corpora["exams"]["expected_documents"]["exam"])
    info.exam_variants = int(corpora["exams"]["expected_documents"]["exam-variant"])
    years = [page.year for page in pages if page.corpus == "exams" and page.year is not None]
    if years:
        info.first_year = min(years)
        info.last_year = max(years)
    figures = json.loads(FIGURES_PATH.read_text(encoding="utf-8"))
    info.figures = sum(entry["corpus"] == "textbook" for entry in figures.get("entries", []))
    info.updated_at = json.loads(CATALOG_PATH.read_text(encoding="utf-8")).get("updated_at", "")
    return info


def build_home(info: SiteInfo) -> str:
    year_span = f"{info.first_year}–{info.last_year}" if info.first_year else "历年"
    return f"""---
title: 首页
hide:
  - navigation
  - toc
---

# 系统架构设计师备考知识库

教材和大纲按入库底本整理，真题来自各版本回忆资料，核心考点精要由 AI 辅助编写。
现有底本、缺失的原始出处与复核范围见[来源说明]({repo_url()}/blob/{BRANCH}/DATA_SOURCES.md)。

<div class="grid cards" markdown>

-   __教材__

    ---

    《系统架构设计师教程》2022 年第 2 版，{info.chapters} 章 {info.sections} 节，
    含 {info.figures} 幅复原 SVG 图表。每节标注教材印刷页，便于回查。

    [从第 1 章开始](textbook/ch01-introduction/index.md)

-   __历年真题__

    ---

    {info.exams} 份首选试卷，覆盖 {year_span}；另有 {info.exam_variants} 份独立备选。
    综合知识答案默认折叠，便于先自测再核对。

    [打开真题总索引](exams/master-index.md)

-   __核心考点精要__

    ---

    {info.guides} 篇 AI 辅助学习手册，按知识依赖组织，附教材回查入口，
    示例与口诀均标为教学归纳。

    [开始复习](study/index.md)

-   __考试大纲__

    ---

    考试说明、三个科目的考试范围与题型举例，共 {info.outline_parts} 个部分。

    [查看大纲](outline/index.md) · [查看当期考务]({EXAM_NOTICE_URL})

</div>

## 怎么用这个站

1. **先读教材**：按章浏览左侧导航，每节正文带印刷页提示，可回原书核对。
2. **用搜索定位概念**：右上角搜索支持中文全文检索，命中章节、真题与精要。
3. **真题当自测**：综合知识每题的答案与解析默认折叠，先作答再展开。
4. **精要当串讲**：按学习顺序阅读，篇末链接回对应教材章节。

!!! info "内容边界"

    本站不是官方教材、官方题库或官方答案。清洗稿来自 OCR 与人工整理，可能含错字、
    断句、题量差异与未经确认的答案；回忆版试卷之间存在冲突时并列保留，不做自动合并。
    教材、大纲、真题与精要的内容权利归各自权利人所有。

## 站点信息

- 内容清单更新于 {info.updated_at}，数量取自仓库机器清单，页面不另维护一套数字。
- 内容源在 [GitHub 仓库]({repo_url()})；勘误与下架请求见仓库 Issues 模板。
- 站点构建脚本与工作流适用 MIT 许可，第三方内容不适用。
"""


def build_nav(pages: list[Page]) -> list[dict[str, object]]:
    nav: list[dict[str, object]] = [{"首页": "index.md"}]

    outline = [page for page in pages if page.corpus == "outline"]
    outline_index = next(page for page in outline if page.kind == "index")
    outline_items: list[dict[str, object]] = [{"大纲总览": outline_index.target}]
    for page in sorted((p for p in outline if p.kind != "index"), key=lambda p: p.order or 0):
        outline_items.append({page.title: page.target})
    nav.append({"考试大纲": outline_items})

    textbook = [page for page in pages if page.corpus == "textbook"]
    textbook_index = next(page for page in textbook if page.kind == "index")
    textbook_items: list[dict[str, object]] = [{"教材总览": textbook_index.target}]
    prefaces = sorted((p for p in textbook if p.kind == "preface"), key=lambda p: p.order or 0)
    textbook_items.extend({"前言": page.target} for page in prefaces)
    chapters = sorted((p for p in textbook if p.kind == "chapter"), key=lambda p: p.order or 0)
    for chapter in chapters:
        children: list[dict[str, object]] = [{"本章导览": chapter.target}]
        sections = sorted(
            (p for p in textbook if p.kind == "section" and p.parent == chapter.page_id),
            key=lambda p: p.order or 0,
        )
        for section in sections:
            children.append({f"{chapter.order}.{section.order} {section.title}": section.target})
        textbook_items.append({f"第{chapter.order}章 {chapter.title}": children})
    nav.append({"教材": textbook_items})

    exams = [page for page in pages if page.corpus == "exams"]
    exam_index = next(page for page in exams if page.kind == "index")
    master_index = next(page for page in exams if page.kind == "master-index")
    exam_items: list[dict[str, object]] = [
        {"真题总索引": master_index.target},
        {"试卷目录": exam_index.target},
    ]
    exam_pages = [page for page in exams if page.kind in {"exam", "exam-variant"}]
    years = sorted({page.year for page in exam_pages if page.year is not None})
    for year in years:
        year_pages = sorted(
            (page for page in exam_pages if page.year == year),
            key=lambda p: (
                SESSION_RANK.get(p.session or "", 9),
                SUBJECT_RANK.get(p.subject or "", 9),
                KIND_RANK.get(p.kind, 9),
                p.title,
            ),
        )
        year_items: list[dict[str, object]] = []
        for page in year_pages:
            label = f"{SESSION_LABELS.get(page.session or '', page.session or '')} "
            label += SUBJECT_LABELS.get(page.subject or "", page.subject or "")
            if page.kind == "exam-variant":
                label += "（独立备选 A65）"
            year_items.append({label.strip(): page.target})
        exam_items.append({f"{year}年": year_items})
    nav.append({"历年真题": exam_items})

    study = [page for page in pages if page.corpus == "study"]
    study_index = next(page for page in study if page.kind == "index")
    study_items: list[dict[str, object]] = [{"精要总览": study_index.target}]
    for page in sorted((p for p in study if p.kind == "guide"), key=lambda p: p.order or 0):
        study_items.append({f"{page.order:02d} {page.title}": page.target})
    nav.append({"核心考点精要": study_items})

    root = next(page for page in pages if page.corpus == "root")
    nav.append({"关于本站": root.target})
    return nav


def yaml_scalar(value: object) -> str:
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, (int, float)):
        return str(value)
    text = str(value)
    # PyMdown's slugify has to reach MkDocs as a Python object; MkDocs loads its
    # config with an unsafe loader, so the tag is passed through verbatim.
    if text.startswith("!!"):
        return text
    return '"' + text.replace("\\", "\\\\").replace('"', '\\"') + '"'


def yaml_dump(value: object, indent: int = 0) -> str:
    pad = "  " * indent
    if isinstance(value, dict):
        lines: list[str] = []
        for key, item in value.items():
            if isinstance(item, (dict, list)):
                lines.append(f"{pad}{yaml_scalar(key)}:")
                lines.append(yaml_dump(item, indent + 1))
            else:
                lines.append(f"{pad}{yaml_scalar(key)}: {yaml_scalar(item)}")
        return "\n".join(lines)
    if isinstance(value, list):
        lines = []
        for item in value:
            if isinstance(item, dict):
                first = True
                for key, sub in item.items():
                    prefix = f"{pad}- " if first else f"{pad}  "
                    if isinstance(sub, (dict, list)):
                        lines.append(f"{prefix}{yaml_scalar(key)}:")
                        lines.append(yaml_dump(sub, indent + 2))
                    else:
                        lines.append(f"{prefix}{yaml_scalar(key)}: {yaml_scalar(sub)}")
                    first = False
            else:
                lines.append(f"{pad}- {yaml_scalar(item)}")
        return "\n".join(lines)
    return f"{pad}{yaml_scalar(value)}"


def build_config(pages: list[Page], repo: str) -> dict[str, object]:
    repo_name = repo.removeprefix("https://github.com/")
    owner = repo_name.split("/")[0]
    site_url = f"https://{owner}.github.io/{repo_name.split('/')[1]}/"
    return {
        "site_name": SITE_TITLE,
        "site_description": SITE_DESCRIPTION,
        "site_url": site_url,
        "repo_url": repo,
        "repo_name": repo_name,
        "docs_dir": "docs",
        "site_dir": "site",
        "use_directory_urls": True,
        "theme": {
            "variant": "classic",
            "language": "zh",
            "font": False,
            "icon": {"repo": "fontawesome/brands/github"},
            "palette": [
                {
                    "media": "(prefers-color-scheme: light)",
                    "scheme": "default",
                    "primary": "indigo",
                    "accent": "indigo",
                    "toggle": {"icon": "material/brightness-7", "name": "切换到深色模式"},
                },
                {
                    "media": "(prefers-color-scheme: dark)",
                    "scheme": "slate",
                    "primary": "indigo",
                    "accent": "indigo",
                    "toggle": {"icon": "material/brightness-4", "name": "切换到浅色模式"},
                },
            ],
            "features": [
                "navigation.tabs",
                "navigation.tabs.sticky",
                "navigation.sections",
                "navigation.indexes",
                "navigation.top",
                "navigation.tracking",
                "search.suggest",
                "search.highlight",
                "toc.follow",
                "content.code.copy",
            ],
        },
        "extra_css": [
            "assets/site.css",
            "https://cdn.jsdelivr.net/npm/katex@0.16.22/dist/katex.min.css",
        ],
        "extra_javascript": [
            "https://cdn.jsdelivr.net/npm/katex@0.16.22/dist/katex.min.js",
            "https://cdn.jsdelivr.net/npm/katex@0.16.22/dist/contrib/auto-render.min.js",
            "assets/site.js",
        ],
        "markdown_extensions": [
            "admonition",
            "attr_list",
            "def_list",
            "footnotes",
            "md_in_html",
            "sane_lists",
            "tables",
            {
                "toc": {
                    "permalink": True,
                    "toc_depth": "2-3",
                    "slugify": "!!python/object/apply:pymdownx.slugs.slugify {kwds: {case: lower}}",
                }
            },
            {"pymdownx.highlight": {"anchor_linenums": True}},
            "pymdownx.inlinehilite",
            "pymdownx.superfences",
            {"pymdownx.arithmatex": {"generic": True}},
            "pymdownx.details",
            {"pymdownx.tasklist": {"custom_checkbox": True}},
        ],
        "nav": build_nav(pages),
        "copyright": "非官方学习资料站 · 第三方内容权利归原权利人所有 · 站点代码采用 MIT 许可",
        "extra": {
            "generator": False,
            "social": [{"icon": "fontawesome/brands/github", "link": repo}],
        },
    }


def main() -> int:
    if BUILD_ROOT.exists():
        shutil.rmtree(BUILD_ROOT)
    DOCS_ROOT.mkdir(parents=True)

    pages = load_pages()
    assign_targets(pages)
    mapping = {page.source: page.target for page in pages}
    repo = repo_url()
    corpora, _ = load_catalog()
    info = collect_info(pages, corpora)

    shutil.copytree(ASSETS_ROOT, DOCS_ROOT / "assets", ignore=shutil.ignore_patterns("*.md"))
    shutil.copytree(SITE_ROOT / "assets", DOCS_ROOT / "assets", dirs_exist_ok=True)

    for page in pages:
        write_page(page, render_page(page, mapping, repo))

    (DOCS_ROOT / "index.md").write_text(build_home(info), encoding="utf-8", newline="\n")
    CONFIG_PATH.write_text(
        yaml_dump(build_config(pages, repo)) + "\n",
        encoding="utf-8",
        newline="\n",
    )

    print(f"pages: {len(pages)}")
    print(f"assets: {sum(path.is_file() for path in (DOCS_ROOT / 'assets').rglob('*'))}")
    print(f"config: {CONFIG_PATH.relative_to(ROOT)}")
    if WARNINGS:
        print(f"warnings: {len(WARNINGS)}")
        for warning in WARNINGS[:20]:
            print(f"  {warning}")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
