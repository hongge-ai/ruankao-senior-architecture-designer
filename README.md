# 系统架构设计师备考知识库

> 全国计算机技术与软件专业技术资格（水平）考试 · 高级资格 · 系统架构设计师

[![Knowledge Base Quality](https://github.com/hongge-ai/ruankao-senior-architecture-designer/actions/workflows/knowledge-base-quality.yml/badge.svg)](https://github.com/hongge-ai/ruankao-senior-architecture-designer/actions/workflows/knowledge-base-quality.yml)

本仓库把考试大纲、教材和历年试题整理为可检索的 Markdown，并独立维护 AI 辅助编写的核心考点精要，采用 **INDEX 索引 + 按需加载** 的方式，便于个人复习及 AI 辅助检索。正文、来源、机器清单与核查记录分层存放，每篇正文都带机器可读的文件头标签，仓库据此生成 GitHub Pages 在线学习站点。

本项目是非官方学习资料库，与考试主管机构、原作者及出版社不存在隶属或授权关系。仓库内容可能含 OCR 错误、回忆版差异和缺失图表。

## 快速开始

**只想在线阅读**：站点由 GitHub Actions 从 `content/` 自动构建，地址形如 `https://<owner>.github.io/ruankao-senior-architecture-designer/`。站点按 `slug` 路由，支持中文全文搜索和暗色模式，综合知识答案默认折叠。首次发布需在仓库 **Settings → Pages** 把 Source 设为 **GitHub Actions**，之后推送 `main` 即自动更新。

**只想看资料**（无需安装任何东西）：直接在 GitHub 上浏览，或 `git clone` 后用任意 Markdown 阅读器打开。入口是 [content/INDEX.md](content/INDEX.md)，再往下是各套语料的 `INDEX.md` 和 [content/02-历年真题总索引.md](content/02-历年真题总索引.md)——先读索引，再按需打开单章，详见[使用方式](#使用方式)。

**想校对内容并提 PR**：需要装 [uv](https://docs.astral.sh/uv/)，然后

```bash
git clone https://github.com/hongge-ai/ruankao-senior-architecture-designer.git
cd ruankao-senior-architecture-designer
uv run python scripts/validate_knowledge_base.py   # 应输出 PASSED: 0 errors
```

看到 `PASSED` 说明环境就绪。修改流程与红线见 [AGENTS.md](AGENTS.md)（含 RULES 规则章节），完整命令见[质量检查](#质量检查)。

**用 AI 辅助检索**：先让工具读 [AGENTS.md](AGENTS.md)（Claude Code 等各家 AI 编码工具通用），里面写明了必须遵守的内容红线、索引优先的读取方式和不得自动合并的同名冲突。

参加当期考试前，请看[机考考务与官方模拟入口](content/00-系统架构设计师考试大纲-清洗版/INDEX.md#当期考试与机考练习)。[真题练习状态](content/02-历年真题总索引.md#练习状态与-2026-年资料入口)列出待核题的使用方式和 2026 年的站外回忆版入口。

## 当前内容与完成度

语料规模与真题数量以[语料总清单](catalog/corpora.json)为准。教材核查进度按章记录，图表与勘误按条登记。

| 目录 | 当前内容 | 状态 |
|---|---:|---|
| [`content/00-系统架构设计师考试大纲-清洗版`](content/00-系统架构设计师考试大纲-清洗版/) | 前言 + 文件材料 + 考试说明 + 3 个考试科目 + 独立题型举例 + 1 个索引 | 69 页扫描图像均已纳入[大纲独立盲核记录](verification/大纲独立盲核记录-2026-09.md) |
| [`content/01-系统架构设计师教材-清洗版`](content/01-系统架构设计师教材-清洗版/) | 前言 + 20 章 / 119 节 + 索引 | 20 章均已按入库 PDF 完成首轮处置和第二轮独立复核。[逐章核查结果](verification/README.md#教材逐章核查结果) |
| [`content/02-历年真题-清洗版`](content/02-历年真题-清洗版/) | 37 份试题正文 + 1 个索引 | 36 份首选稿与 1 份独立备选（A65）均为非官方整理。另有目录外的[真题总索引](content/02-历年真题总索引.md) |
| [`content/03-核心考点精要`](content/03-核心考点精要/INDEX.md) | 11 篇手册 + 1 个索引 | AI 辅助编写的非官方学习摘要，按公共考试范围与复习优先级组织 |
| [`sources/00-系统架构设计师考试大纲`](sources/00-系统架构设计师考试大纲/) | 来源说明 | 69 页扫描件（无文本层），源 PDF 已入库 |
| [`sources/01-系统架构设计师教材`](sources/01-系统架构设计师教材/) | 来源说明 | 2022 年第 2 版，720 页 OCR 重建文本 PDF，已入库 |
| [`sources/02-历年真题`](sources/02-历年真题/) | 33 份试题文件 | 本地原始材料；质量、题量和答案来源不一 |
| [`sources/02-历年真题(补充)`](sources/02-历年真题%28补充%29/) | 20 份试题文件 | 补充来源；与原始材料存在同名但内容不同的文件 |

两个真题来源目录共收录 53 份文件。17 组同名冲突保留独立版本。首选稿、独立备选与来源文件合计对应 90 条版本记录，映射见[真题清单](catalog/exams.json)。

教材正文引用的 343 幅复原 SVG 均已收录在[图表登记簿](catalog/figures.json)。[勘误登记簿](catalog/errata.json)现有 53 条。目前有 136 条待核记录，对应 143 个关联编号，具体字词、公式和图表细节见[教材 OCR 未决清单](verification/教材OCR未决清单.md)。

## 教材范围

仓库中的教材为《系统架构设计师教程》**2022 年 11 月第 2 版**，不是第 4 版。书目信息为：叶宏主编，清华大学出版社，ISBN `978-7-302-61992-5`。全书共 20 章：

| 篇章 | 覆盖范围 |
|:---:|---|
| 上篇：基础知识 | 计算机系统、信息系统、信息安全、软件工程、数据库设计、架构设计基础、质量属性与评估、可靠性、架构演化、未来信息技术 |
| 下篇：架构设计理论与实践 | 信息系统架构、层次式架构、云原生架构、SOA、嵌入式系统架构、通信系统架构、安全架构、大数据架构、论文写作 |

版次依据见教材清洗稿中的 [前言](content/01-系统架构设计师教材-清洗版/前言.md)；详细来源和派生关系见 [DATA_SOURCES.md](DATA_SOURCES.md)。

## 目录结构

仓库按**职责**分层，而不是按资料堆放：

```text
content/                             # 正文层：网页展示与 AI 检索的唯一取数根目录
  INDEX.md                           # 正文总索引
  00-系统架构设计师考试大纲-清洗版/  # 大纲清洗稿
  01-系统架构设计师教材-清洗版/      # 教材清洗稿
  02-历年真题-清洗版/                # 经整理、交叉校对的优先阅读稿
  03-核心考点精要/                  # AI 辅助学习手册，与第三方清洗稿区分
  02-历年真题总索引.md               # 人工/AI 查询真题的统一入口与首选文件规则
sources/                             # 来源层：第三方原始材料与其书目事实
  00-系统架构设计师考试大纲/         # 源扫描件（已入库）与说明
  01-系统架构设计师教材/             # 源 PDF（OCR 重建文本，已入库）与说明
  02-历年真题/                       # 真题本地原始材料
  02-历年真题(补充)/                 # 真题补充材料（含同名冲突文件）
catalog/                             # 清单层：结构与数量的唯一真相
  corpora.json                       # 语料总清单：层根、各语料文档数、来源校验值
  exams.json                         # 真题机器可读清单（36 份 canonical、来源版本与同名冲突映射）
  errata.json                        # 勘误登记簿，按条关联正文与证据
  figures.json                       # 图表登记簿，按图关联正文、SVG 与核查记录
assets/                              # 资产层：存放根据现有底本整理的 SVG 图表
verification/                        # 核查记录旁路目录（与正文隔离，不纳入内容门禁）
site/                                # 站点层：Pages 构建脚本、依赖锁与主题资源（不纳入内容门禁）
  build_site.py                      # 生成 Zensical 使用的 Markdown 源树与配置
  requirements.in / requirements.txt # 独立锁定的站点构建依赖，不进 pyproject.toml
  assets/                            # 站点 CSS 与 KaTeX 渲染脚本
scripts/validate_knowledge_base.py   # 知识库质量检查入口
pyproject.toml                       # uv 工具链声明：Python 3.13 与 lint 依赖组
uv.lock                              # 锁定依赖版本
.github/workflows/knowledge-base-quality.yml # 持续集成质量门禁
.github/workflows/pages.yml          # 构建站点并部署到 GitHub Pages
AGENTS.md                            # 唯一治理文件：项目规范 + RULES 规则章节（清洗标准、图表处理、权利边界、贡献流程）
DATA_SOURCES.md                      # 出版信息、来源链与可追溯性限制
SECURITY.md                          # 脚本安全问题与敏感材料的私密上报渠道
LICENSE                              # 许可范围说明：代码 MIT，第三方内容未授权
LICENSE-CODE                         # 仅适用于项目自有脚本和工作流的 MIT 许可证
```

教材和大纲遵循 `INDEX.md + 分章文件` 结构。读取资料时先看对应目录的 `INDEX.md`，再只打开需要的章节，避免一次载入全部内容。

### 文件头标签

`content/` 下每个 Markdown 都以一段扁平的 YAML 标签开头，供网页路由和知识库索引使用：

```yaml
---
id: "textbook-ch07"
corpus: "textbook"
slug: "ch07-architecture-design-fundamentals"
title: "系统架构设计基础知识"
kind: "chapter"
order: 7
source_pages: "248-270"
---
```

`slug` 是纯 ASCII 短名，用来生成不含中文的网址；`id` 全仓库唯一，真题的 `id` 与 `catalog/exams.json` 逐条对应。取值范围由 `catalog/corpora.json` 约束，并由质量门禁逐项校验。新增正文文件时必须一并补齐，否则检查不通过。

教材的正文再细一层：每章是一个目录 `第XX章-标题/`，其中 `INDEX.md` 为章入口（上例即章的标签），各节为 `第NN节-标题.md`，标签形如：

```yaml
---
id: "textbook-ch07-s01"
corpus: "textbook"
slug: "ch07-01-software-architecture-concepts"
title: "软件架构概念"
kind: "section"
order: 1
parent: "textbook-ch07"
source_pages: "248-254"
---
```

## 使用方式

1. **快速复习**：从 [核心考点精要](content/03-核心考点精要/INDEX.md) 开始，阅读速查表、易混点、自测与答题方法。排序是教学建议，不是考频或分值预测；用篇末链接回查教材，不能以手册代替全部考试范围。
2. **查大纲或教材**：先读 [content/INDEX.md](content/INDEX.md)，再进入对应语料的 `INDEX.md`；遇到可疑字词、公式或图表时，对照仓库现有 PDF 页面或 OCR 文本。
3. **做历年真题**：必须先读 [content/02-历年真题总索引.md](content/02-历年真题总索引.md)，再打开其中标注的“首选文件”；不要在两个同名来源中随机选择。自动化工具可读取 [`catalog/exams.json`](catalog/exams.json)。
4. **使用 AI**：先提供索引，再提供与问题直接相关的章节；要求 AI 区分底本内容与推断，不要让它替你裁定答案。
5. **引用或作出重要判断**：回到考试主管机构、出版社或其他权威来源复核。本仓库不提供正确性、完整性或时效性保证。

适合的使用场景包括按考点检索、章节讲解、知识串联、错题整理和论文框架练习；不适合把仓库内容直接视为官方答案或逐字可靠的教材电子版。

## Markdown、SVG 与 OCR 校对

校对以仓库现有 PDF 页面或 OCR 文本为底本，结合上下文尽量修正能判断的文字、结构、公式和图表错误。正文用 Markdown 保存，图表用独立 SVG 保存，便于按章节阅读、检索和回查。

- 核对图表时，结合 PDF 页面可见的线条、OCR 标签和正文说明判断图表结构。能确认的部分转写为 SVG，无法确认的细节留空，整体无法判断时保留题注和正文说明。[图表登记簿](catalog/figures.json)
- 难以判定的字词、公式和图表细节保留现状，待核事项集中记录。[教材 OCR 未决清单](verification/教材OCR未决清单.md)

校对和图表整理的具体做法见 [AGENTS.md](AGENTS.md#图表与公式处理)。

## 数据来源与内容政策

- 教材、大纲、试题、答案及其 OCR/清洗派生文本仍可能受第三方著作权或其他权利保护；本仓库不主张拥有这些第三方内容的版权。
- 仓库内试题包括公开回忆版和解析资料的汇编，并非全部来自官方发布，答案也并非官方标准答案。
- 只有项目原创的脚本（`scripts/`、`site/`）和 GitHub Actions 工作流适用 [LICENSE-CODE](LICENSE-CODE) 中的 MIT 许可证；该许可不覆盖核心考点精要或任何第三方内容、OCR 文本、试题、答案、图片或出版物版式。
- 详细边界、贡献要求、勘误和权利人下架流程见 [AGENTS.md 的「内容与权利政策」](AGENTS.md#内容与权利政策)。

## 质量检查

### 安装 uv

本仓库的检查脚本用 [uv](https://docs.astral.sh/uv/) 管理运行环境：解释器要求 Python 3.13 及以上（见 `pyproject.toml` 的 `requires-python`），依赖锁定在 `uv.lock`。**只需安装 uv**，Python 与依赖都由它自动准备，不需要手动 `venv` 或 `pip install`。

```bash
# macOS / Linux
curl -LsSf https://astral.sh/uv/install.sh | sh
# Windows（PowerShell）
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
# 或者用已有的 Python 工具链
pipx install uv    # 亦可 pip install uv
```

### 运行检查

在仓库根目录执行（本机没有 3.13+ 时 uv 会自动下载一个并创建 `.venv/`，约需一分钟；之后都是秒级）：

```bash
uv run python scripts/validate_knowledge_base.py        # 主质量门禁
uv lock --check                                         # 验证 uv.lock 与 pyproject.toml 一致
uv run --group lint ruff check scripts/ site/           # 脚本 lint
uv run --group lint ruff format --check scripts/ site/  # 核对脚本格式
```

通过时主门禁输出 `PASSED: 0 errors`。脚本不联网、不修改正文，只读取仓库文件并打印结论；`validate_knowledge_base.py` 仅用标准库。

### 构建站点

站点构建依赖单独锁在 `site/requirements.txt`，不进入 `pyproject.toml`，主门禁仍保持零第三方依赖。生成物在 `tmp/site/`，不提交：

```bash
uv run --locked python site/build_site.py
uv run --locked --with-requirements site/requirements.txt zensical build --strict -f tmp/site/mkdocs.yml
uv run --locked --with-requirements site/requirements.txt zensical serve -f tmp/site/mkdocs.yml  # 本地预览
```

`build_site.py` 读取 frontmatter，把正文映射为按 `slug` 路由的 Markdown 源树；站内链接改写为相对路径，指向 `sources/`、`catalog/`、`verification/` 的链接改为 GitHub 地址；综合知识的答案与解析折叠为可展开块。`.github/workflows/pages.yml` 在推送 `main` 或手动触发时执行同一组命令并部署。

PR 质量门禁严格构建 Zensical 站点，在 Chromium 中检查首页、中文搜索、考试提示、每道综合知识题的独立折叠及教材图表的辅助描述。

每次 Pages 部署成功后，`verify figure descriptions` 任务根据图表登记簿逐张核对线上教材。任务检查页面描述的关联、Chromium 无障碍树中的描述，以及线上 SVG 是否与部署提交一致。失败时，Actions 运行摘要列出图表编号、线上页面链接和失败原因。

`validate_knowledge_base.py` 检查四层目录是否齐备、正文文件头标签是否完整且唯一、各语料文档数是否与 `catalog/corpora.json` 一致、索引与本地链接、章节文件名、题量元数据、标题层级、高风险 OCR 词、真题 manifest 与两份索引的一致性、UTF-8/CRLF 字节规范，以及 uv 工具链各处版本固定值是否互相一致。`.github/workflows/knowledge-base-quality.yml` 用同一套 uv 命令执行质量门禁；检查通过不等同于内容已获考试主管机构或出版社认证。

## 勘误与反馈

发现 OCR 错误、内容缺失、来源标注问题或答案争议时，请在 [GitHub Issues](https://github.com/hongge-ai/ruankao-senior-architecture-designer/issues) 写明文件路径、位置和可回查的判断依据，例如底本页码、OCR 片段或相关上下文。权利人或其授权代表提出下架、署名或许可相关请求时，请按 [AGENTS.md 的「内容与权利政策」](AGENTS.md#内容与权利政策)中的流程联系维护者；不要在公开 Issue 中提交身份证件、合同等敏感材料。
