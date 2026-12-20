# AGENTS.md

本文件是本仓库**唯一的治理文件**，适用于人类贡献者及各类 AI 编码工具。项目规范定义环境、数据流、不变量、读取约定与提交规则。[RULES 规则与标准](#rules-规则与标准)收录清洗、图表、内容权利及贡献细则。

## 项目规范：软考高级系统架构设计师备考资料

本仓库不是应用程序，而是一个**受治理的知识库**：把系统架构设计师考试的大纲、教材（OCR 提取）和历年真题整理为可检索的 Markdown，并用 Python 脚本 + CI 强制一组不变量，保证内容可复核、可追溯、不冒充官方。编辑时真正的难点不在改字，而在**同步维护正文、数据清单、人工索引与校验脚本四者之间的一致性**。

### 内容架构与数据流

- 正文、网页与检索均以 [content/INDEX.md](content/INDEX.md) 为入口。原始材料在 [sources/](sources/README.md)，题图和教材图表在 [assets/](assets/README.md)。
- [机器清单](catalog/README.md)登记语料规模、版本映射、勘误和图表。数量断言统一从总清单读取。文件头、正文、清单与索引同步修改。
- [verification/](verification/README.md) 只保留未决项、无法从底本直接还原的依据、版本对照和学习统计。变更历史由 Git 保存，不另建分轮报告。

### 正文文件头标签（frontmatter）

`content/` 下**每个** Markdown 必须以一段扁平 YAML 开头，供网页路由与知识库索引使用。格式刻意受限——**不嵌套、不用列表、每行 `key: value`、字符串加双引号、整数不加**——因为校验器只用标准库解析，不能引 PyYAML：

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

| 字段 | 必填范围 | 取值 |
|---|---|---|
| `id` | 全部 | 全仓库唯一；真题的 `id` 必须与 `catalog/exams.json` 的 `id` 集合完全相等 |
| `corpus` | 全部 | `root` / `outline` / `textbook` / `exams` / `study` |
| `slug` | 全部 | 纯小写 ASCII，用 `-` 连接；同一语料内唯一；网址由它生成，中文文件名不参与路由 |
| `title` | 全部 | 中文标题，非空 |
| `kind` | 全部 | `root-index` / `index` / `master-index` / `preface` / `chapter` / `section` / `exam` / `exam-variant` / `guide` |
| `order` | `preface`、`chapter`、`section`、`guide` | 整数，前言为 0；`section` 为章内序号；`guide` 为建议学习顺序（1–99，语料内唯一） |
| `derivation` / `authority` | `study` 的全部文档（含索引） | 固定双引号字符串 `ai-assisted` / `unofficial` |
| `parent` | `section` | 所属章的 `id`；节的 `id` 必须是它加 `-sNN` 后缀 |
| `source_pages` | 教材 `chapter`、`section` | 印刷页范围，形如 `"248-270"`；节的范围必须落在所属章范围之内 |
| `year` / `session` / `subject` | `exam`、`exam-variant` | 整数年份；`h1`/`h2`；`comprehensive`/`case-analysis`/`essay` |

新增或删除正文文件时，必须同步改 `catalog/corpora.json` 的 `expected_documents`，否则门禁会报数量不符。

核查依据与正文分开。校验器检查核查目录的编码、换行、代码围栏和本地文件链接，不判断证据内容。

### 命令

环境由 **uv** 管理，解释器由 uv 按 `requires-python = ">=3.13"` 自动选择（优先复用本机已装的 3.13+），依赖锁定在 `uv.lock`。**所有脚本必须经 `uv run` 执行**，不要直接调用系统 `python`/`python3`。本机没有可用解释器时 uv 才会自动下载，并在项目内创建 `.venv/`（已被 `.gitignore` 忽略），无需手动 `venv`/`pip`。

```bash
# 主校验门禁（仅标准库；CI 必跑，本地交付前必跑）
uv run python scripts/validate_knowledge_base.py
# 依赖/锁文件维护
uv lock --check   # 断言 uv.lock 与 pyproject.toml 一致（CI 必跑）
uv lock           # 改了 pyproject.toml 后重新锁定，并提交 uv.lock
# 代码风格（CI 必跑；ruff 固定在 lint 组，默认不装）
uv run --group lint ruff check scripts/ site/
uv run --group lint ruff format scripts/ site/    # CI 用 ruff format --check
# 站点（GitHub Pages；依赖独立锁在 site/requirements.txt，不进 pyproject.toml）
uv run --locked python site/build_site.py
uv run --locked --with-requirements site/requirements.txt zensical build --strict -f tmp/site/mkdocs.yml
uv run --locked --with-requirements site/requirements.txt zensical serve -f tmp/site/mkdocs.yml  # 本地预览
```

- 工具链文件：`pyproject.toml`（`requires-python = ">=3.13"`、`[tool.uv] package = false` + `required-version = ">=0.10"`、`[dependency-groups]` 仅 `lint = ["ruff==0.16.4"]`、`[tool.ruff]` 行宽 120）、`uv.lock`（必须入库）。本仓库不是可安装的包，uv 只负责按 `requires-python` 准备解释器与按需依赖。
- `validate_knowledge_base.py` 只依赖标准库，**不要**给它加第三方依赖；`lint` 是非默认组（`--group` 按需同步），因此主门禁在没有任何第三方包的环境里也必须通过。
- ruff 配置刻意不启用 `E501`（中文字符串无法拆行）和 `RUF001/002/003`（全角标点对中文项目是纯误报，会触发 305 次）。
- CI（`.github/workflows/knowledge-base-quality.yml`）检出后用 `astral-sh/setup-uv`（按 SHA 固定）装 uv，再跑 `uv lock --check` + 主门禁 + `py_compile` + `ruff check` + `ruff format --check`；`uv run --locked` 保证 CI 不会偷偷改锁文件。
- 无测试框架：`validate_knowledge_base.py` 是单文件顺序执行的 `Validator` 类，校验器本身即“测试”。改脚本后整跑即可，没有单测可单独运行。
- 站点构建：`site/build_site.py` 读取正文、资产和相关清单，按 frontmatter `slug` 生成 `tmp/site/docs/` 下的 Markdown 源树及供 Zensical 使用的 `tmp/site/mkdocs.yml`；`tmp/` 已被忽略，产物不提交。`site/requirements.in` 是直接依赖，`site/requirements.txt` 由 `uv pip compile site/requirements.in --universal -o site/requirements.txt` 生成，改依赖后必须重新生成并提交。`.github/workflows/pages.yml` 在推送 `main` 或手动触发时构建并部署；首次发布需在仓库 **Settings → Pages** 把 Source 设为 **GitHub Actions**。
- 站点只做展示层改写：站内链接转相对路径，指向 `sources/`、`catalog/`、`verification/` 的链接转 GitHub 地址，综合知识答案折叠，页首插入非官方提示。这些改写**不得写回** `content/`。

### 关键不变量（改内容必须同步更新）

数量类断言统一存放在 `catalog/corpora.json`，校验器从那里读取，不再硬编码。改动任何正文/题目时，必须让下列约束在**清单 JSON + frontmatter + 索引 + 正文**里同时成立，否则校验必红：

- 四层结构：`content/INDEX.md`、`sources/README.md`、`catalog/README.md`、`assets/README.md` 必须存在；`sources/00-…`、`sources/01-…` 各须有 README 说明已入库的源 PDF；`.gitignore` 必须保留 `*.pdf` 默认忽略规则，并通过 `!` 反选放行 `corpora.json` 登记的源 PDF。
- `catalog/corpora.json`（schema 2）：`layers` 中每个路径必须是真实目录；`root_index.path` 必须是 `content/INDEX.md`；`corpora` 必须恰好是 `outline`/`textbook`/`exams`/`study`；每个 `sha256` 必须是 64 位小写十六进制**且同时出现在 `DATA_SOURCES.md`**（防两处漂移）；`kind: "pdf"` 的 source 必须标 `committed: true`，其文件必须被 git 跟踪且字节数、SHA-256 与入库文件逐字节一致，`.gitignore` 须有对应 `!` 反选行（校验器双向核对 git 跟踪的 PDF 集合与登记清单）。
- frontmatter：`content/` 下每个 md 都要有；必填字段齐全；`id` 全仓库唯一；`slug` 语料内唯一且为小写 ASCII；按 `(corpus, kind)` 统计的文档数必须等于 `expected_documents`；`kind=exam` 的 `id` 集合必须等于 `catalog/exams.json` 的 `id` 集合。
- 教材章节：各节同父标题不得重号。章目录名须匹配 `第XX章-标题`，节文件名须匹配 `第XX节-标题.md`；每个 `kind: "section"` 的 `parent` 必须是某个真实存在的章 `id`，`id` 必须是 `<章id>-sNN`，`source_pages` 必须落在所属章的范围内。
- 真题：36 份 canonical、17 组同名冲突、90 份 source_versions、53 份来源正文（值取自 `corpora.json` 的 `invariants`）；每份 source_version 的 `path` 必须真实存在、落在 `source_catalog` 对应根目录下，且与该卷的 `preferred`/`alternatives` 完全对应；canonical 集合必须与两个来源目录中的试卷文件一一对应，无遗漏、无多余。
- 真题清洗稿结构：`题目数量/主试题数量` 声明必须与 manifest 的 `item_count` 一致；综合知识须有连续 `第N题` 标题、逐题核对一个 `**正确答案：`（有效选项或「待核」）以及恰各一个 A–D 选项。经核查保留 A–E 的回忆版题，在卷首 `five_option_questions` 以双引号包裹的逗号分隔题号登记，并在年度核查记录中说明依据；案例分析/论文的主试题标题须唯一升序且数量一致。
- manifest（schema 4）：顶层仅有 `schema_version`、`updated_at`、`source_catalog`、`exams`；每卷 `notes` 非空且与两份索引的说明列逐字一致（总索引中同名冲突卷的说明带 `**同名冲突，禁止自动混并。**` 前缀）。
- 勘误登记簿（`catalog/errata.json`，schema 2）：顶层仅 `schema_version`、`updated_at`、`entries`；每条 `id` 全簿唯一、`corpus` 必须是登记语料、`file` 必须落在该语料 `content_root` 内、`anchor` 必须在所指正文中**恰好出现一次**、`kind` 为 `typo` 时 `corrected` 必须出现在 `anchor` 内且不等于 `original`。条目内的 note 必须保留判断依据。
- 图表登记簿（catalog/figures.json，schema 2）逐项登记唯一 ID、语料、正文、唯一图题、SVG 路径、页码或 HTTPS 来源和判断依据。正文必须引用对应 SVG，资产目录内的 SVG 均须登记。
- 工具链：`pyproject.toml` 的 `requires-python` = `>=3.13`、`project.dependencies` 必须为空、`tool.uv.package` = `false`、`dependency-groups` 必须恰好是 `lint` 一组且只含一条 `==` 精确 pin（ruff）；`uv.lock` 的 `requires-python` 也须为 `>=3.13`。改任一处都要跑 `uv lock` 并提交锁文件。
- 全部 Markdown 必须是**标准 UTF-8（无 BOM）+ CRLF**，不得含裸 CR；校验器逐字节检查。每个存放正文的目录（含教材的每个章目录）都要有 `INDEX.md`，不得超过 200 行，且必须收录本目录下全部 Markdown 与各子目录的 `INDEX.md`；清洗目录与核心考点精要内标题不得跳级；三个清洗目录**递归**扫描 `兰亭图书阁`、`Outer Jion` 等高风险 OCR 残留词。
- **路径命名不得含小数点**：文件名与目录名中除扩展名分隔符外不得出现 `.`，序号与标题一律用 `-` 连接（`02-历年真题-清洗版/`，不是 `02.历年真题-清洗版/`）。只有 `.github/`、`.gitignore`、`.gitattributes` 这类以点开头的约定名例外。校验器逐条扫描已跟踪路径。
- 站点：`tmp/site/` 是生成物，不得提交；`site/requirements.txt` 必须与 `site/requirements.in` 经 `uv pip compile` 保持一致；站点生成不得回写正文层或改变清单计数。PR 质量门禁执行严格构建和 `site/check_built_site.py`，验证中文搜索、考试提示、独立答案折叠和图表的辅助描述。

### 懒加载与阅读约定

- 先读 `content/INDEX.md` 定位语料，再读该语料的 `INDEX.md`（≤ 200 行）：章节编号、标题、文件路径，可含摘要与页码范围。**先读 INDEX，再按需打开单章**，不要一次性载入全部章节。
- 大纲正文是独立单元，文件名前缀按底本内容顺序排列；不得把清洗稿拆分形成的编号误当作连续章节。当前结构为：前言 → 卷首文件材料 → 一、考试说明 → 二、考试范围（科目 1、2、3 各自成篇）→ 三、题型举例（独立成篇）。**教材的每一章是一个目录** `第XX章-标题/`：目录里的 `INDEX.md` 是该章入口（frontmatter `kind: "chapter"`，含章导语与本章各节一览），正文按节拆成 `第NN节-标题.md`（`kind: "section"`），每节一个文件。读教材时**先读章 `INDEX.md` 定位到节，再打开单节文件**，不要整章载入。
- 节文件的标题层级整体上提一级。`N.M` 节标题使用 `#`，下一级标题依次使用 `##`、`###`。
- 每文件在 frontmatter 之后带章节标题层级，保留可辨认的标题、表格与列表结构。
- 目录与文件名用 `-` 分段，名称内不出现小数点（见[关键不变量](#关键不变量改内容必须同步更新)）。
- 跨章问题分别读取相关章节后综合回答。
- 需要按主题、年份或科目批量筛选时，先读 frontmatter 标签，不要靠猜文件名。

### AI 辅助学习手册

`content/03-核心考点精要/` 是独立的 `study` 语料，允许摘要、解释、记忆口诀、工程补充、自编练习和答题模板，须明确标识为学习资料。第三方清洗稿仍遵守按底本校对的规则，手册不得反向覆盖它们。

- 面向公共考试范围组织，不将个别学习者的职业背景、薄弱项、考试日期或学习日程写入手册；个性化辅导留在聊天中。
- 先读该目录 `INDEX.md`；只收录已经形成的手册，后续主题可以列为无链接的教学路线，不创建空白占位文档。顺序依据跨科目价值与知识依赖，无统计证据不声称“必考”“高频”或预测分值。
- 索引使用 `kind: index`，手册使用 `kind: guide`；所有文件均直接位于该语料根目录，`corpus: study`、`derivation: ai-assisted`、`authority: unofficial` 为必填标签。手册文件名为 `NN-标题.md`，NN 与 `order` 一致且不重复；ID 与 slug 延续全仓库规则。
- 每篇包括学习范围与优先理由、核心概念、易混点及适用条件、作答方法、带教学参考答案的自测、具体教材或清洗正文回查链接。校验器要求至少链接一篇真实存在的清洗正文（不能只有 INDEX）；这只验证可追溯入口，不自动认证事实或语义覆盖。
- 教材归纳、记忆口诀、工程补充、自编示例必须清楚区分。示例不写成真实项目事实，自测不写成真题或官方答案。统计依据放 `verification/`；手册可保留教学性质的回查链接、覆盖边界与适用条件。
- 本系列可使用自行编写的 Markdown 对照表。引用已收录的图表时链接对应正文或 SVG。
- 清单登记 `derivation: ai-assisted`、`source.kind: markdown`、`source_roots: []`，表示没有新增原始材料，各篇复用已有清洗正文。新增手册必须同步索引、`expected_documents` 和必要的来源说明。
- 考频统计使用 manifest 首选卷并保留逐题归类，不混入独立备选或重复计多版本同题；增加年份时同步索引、篇首摘要及 `verification/` 记录。覆盖表按大纲条目、教材节对应实际手册段落，完整／简述／缺失须保守判断；内容变化时同步覆盖映射与边界，不以名词命中判完整。
- AI 学习手册不适用代码 MIT 许可；引用内容仍受原有权利边界约束。

### 真题加载规则

- 查真题先读 `content/02-历年真题总索引.md`（自动化读 `catalog/exams.json`），只用索引标注的“首选文件”；36 个首选均为清洗目录标准名文件。
- `sources/02-历年真题` 与 `sources/02-历年真题(补充)` 中的同名文件内容可能不同：**17 组同名冲突禁止随机选择、自动拼接、覆盖或去重合并**，差异只能人工逐项吸收。
- 2023 下综合知识有 B75（首选）与 A65（独立备选）两套题序，同样禁止拼接。
- 回忆版、公开解析版、原始整理版都不是官方标准答案；来源冲突时并列保留多版本，不得自行裁决或拼接。

### 内容治理红线

以下规则的完整文本见本文件末尾的 **RULES 规则与标准** 章节，编辑相关内容时必须遵循：

- **清洗与校对**：以仓库现有 PDF 或 OCR 文本为底本。结合页面中可辨认的内容、同节上下文和跨章节互证，尽量修正有依据的重建错误。保留内容原意，正文用 Markdown 保存，图表用独立 SVG 保存。参见[清洗与校对标准](#教材-markdown-清洗与校对标准)和[图表与公式处理](#图表与公式处理)。
- **复核与记录**：按现有底本复核正文和图表，能判定的问题直接修正。证据不足的内容保留现状；需要后续复核的项目记录在 `verification/`，教材未决项集中登记在[教材 OCR 未决清单](verification/教材OCR未决清单.md)。`verification/` 保留现行内容所需的核查依据与当前未决项。
- **不造假**：无法确认的题面、选项、空号、连线、答案不得凭空补写，也不得写成已经确认；宁可缺失，不可编造。
- **正文只放正文**：清洗稿正文只保留题面/课文、图表题注、共用题干、作答规则与题量声明；过程记录、来源清单、核验结论不写进正文，必要依据写入清单或 [verification/](verification/)。正文层的元数据只能以 frontmatter 形式出现，不要在正文段落里另写一份数量或来源说明。
- **数字只有一处真相**：份数、章节数、冲突组数一律写进 `catalog/corpora.json`，正文和 README 只做人类可读的转述；校验器以清单为准。
- **勘误登记**：日常 OCR 和版式修正直接更新清洗稿，需留存依据的修订写入 `verification/`。维护 `catalog/errata.json` 中已有登记与正文的一致性；`kind: "noted"` 的存疑项保留底本写法。核查说明放在记录中。
- **权利边界**：教材/大纲/真题/答案及其 OCR/清洗派生文本均为第三方内容，仓库不主张版权；仅 `scripts/`、`site/` 与 `.github/workflows/` 中的项目自有代码适用 [LICENSE-CODE](LICENSE-CODE)（MIT）。边界与来源见 [内容与权利政策](#内容与权利政策)、[DATA_SOURCES.md](DATA_SOURCES.md)。两份已登记源 PDF 按治理决定入库；除此之外不得提交任何未登记的源 PDF/扫描件、盗版 PDF、下载链接或访问凭据。

### 提交与协作

- 改动及评审步骤见[贡献流程](#贡献流程)。更新来源与清单后运行主门禁。commit message 中不要添加任何 AI 工具署名或 `Co-Authored-By` 之类的尾注。PR 用 `.github/pull_request_template.md`，勘误/下架走 `.github/ISSUE_TEMPLATE/`。
- **合并授权（2026-10-26 定稿）**：**合并到 `main` 必须由维护者以人类身份明确说「合并 / merge」**。CI 通过、自查完成、PR 已开、方案已确认、任务「做完/完成」等均**不构成**合并授权；自动化代理与协作者不得据此推断或自行合并。允许的操作边界：修改文件、提交到工作分支、推送工作分支、开/更新 PR、请求评审；**不得**在未获明确指令时合并 PR、推送 `main`、force push、改写历史或删除分支。单人维护时的自查只替代「另一名维护者复核」，不替代「合并授权」。
- 换行符：`.md` 用 **CRLF**，`.py`/`.json`/`.yml`/`.yaml`/`.toml`/`uv.lock` 用 **LF**（见 `.gitattributes`、`.editorconfig`）；**所有文本文件统一为标准 UTF-8，不加 BOM**。
- 不入库：未登记的 PDF 与扫描图（`*.pdf` 默认忽略，仅 `catalog/corpora.json` 登记为 `committed: true` 的两份源 PDF 通过 `!` 反选入库；`sources/**` 下的图片格式仍一律忽略）、渲染/提取草稿（`tmp/`）、虚拟环境（`.venv/`）、`.claude/`。**`uv.lock` 必须入库。**

## RULES 规则与标准

### 教材 Markdown 清洗与校对标准

适用于大纲、教材清洗稿。先读索引，按物理页和印刷页定位入库 PDF。结合可辨认图像、OCR 文本、同节上下文和跨章互证判断。教材大部分页面为 OCR 重建文本，只有实际扫描覆盖的区域能用来确认纸书字形。

1. 先对照底本补齐断句、换页、列表和题干，保留原意及有信息价值的示例、反例和条件。正文不添加推测、教学解释或整理说明。
2. 按底本恢复标题层级、枚举、分问、表格和代码。不得把正文中的章节引用当作标题。列表和拼栏要分开，无法恢复整表时保留题名和能确认的数据。
3. 清除页眉页脚、页码、出版宣传、水印和混入正文的图内碎片。按上下文修正可判断的术语、协议名、标点、公式与编号，不能确认时保留原文并登记疑点。
4. 对照修改前后段落，确认无遗漏、重复、伪标题或残句。普通断行和排版不另写报告。需要留存的勘误在清单内写明原文、页码、唯一锚点及判断理由，存疑项沿用底本。

### 图表与公式处理

根据仓库现有 PDF 页面或 OCR 文本整理有编号的图和表，尽量修正可判定的识别与排版错误。可结合页面中的图线、表格网格、OCR 标签和正文说明，核对节点、连线方向、分组和单元格关系。只转写现有材料能够支持的内容，单个标签或零散词串不足以确定整体结构。

- 能够判定的图表保存为独立 SVG，以 Markdown 图片语法引用。保留承载信息的布局关系，可调整字号、行距等以改善可读性。
- 无法判定的局部细节留空，在 SVG 的 `<desc>` 或核查记录中说明。整体结构无法判定时保留题注和已有正文说明。正文未引用的纯装饰图形可省略。
- 每份新增或修订的 SVG 交付前先渲染，再由干净上下文的子代理依据现有 PDF 或 OCR 文本独立核对标签、层级、连线或表格结构，发现差异后修订复验。
- SVG 放入 `assets/figures/<语料 id>/<章节 slug>/`，按图表编号命名，使用 UTF-8 无 BOM 并提供 `<title>` 和 `<desc>`。新增图表逐项登记到 `catalog/figures.json`，以正文中唯一的图题或表题为锚点。
- 保留题注及正文中的图表引用，清理混入段落的 OCR 标签、坐标碎片和乱码。
- 公式优先用 KaTeX（`$` 或 `$$`）表达；无法可靠转写时，保留已有的文字说明或公式片段，并记录待核处。

### 内容与权利政策

#### 1. 适用范围与项目定位

本政策适用于本仓库中的教材、考试大纲、历年试题、答案、解析、OCR 文本、清洗稿、AI 辅助学习手册、图片、脚本、工作流和项目文档。

本仓库是非官方、非商业的个人学习资料整理项目，与考试主管机构、原作者、出版社以及被引用的网站不存在隶属、合作或授权关系。资料被收录、OCR、清洗或重新排版，不表示其权利状态发生变化，也不表示维护者取得或主张第三方内容的著作权。

#### 2. 权利边界

##### 2.1 第三方内容

下列内容可能受第三方著作权、商标权、数据库权利或其他权利保护：

- `sources/00-系统架构设计师考试大纲/` 登记的考试大纲（含已入库的源扫描 PDF）与 `content/00-系统架构设计师考试大纲-清洗版/` 中的 OCR/清洗派生文本；
- `sources/01-系统架构设计师教材/` 登记的教材，含已入库的源 PDF（OCR 重建文本），以及 `content/01-系统架构设计师教材-清洗版/` 中的 OCR/清洗派生文本；
- `sources/02-历年真题/`、`sources/02-历年真题(补充)/` 与 `content/02-历年真题-清洗版/` 中的试题、题面、答案、解析和公开回忆版内容；
- 从出版物或外部网站恢复的图片、表格、版式、引用和其他素材。

相关权利归各自权利人所有。本仓库不对上述内容授予开源许可，也不保证使用者因访问本仓库即获得复制、传播、改编、训练模型或商业使用的权利。使用者应自行确认其使用行为符合适用法律、来源网站条款和权利人的许可条件。

“仅供学习”“注明来源”或“经过 OCR/清洗”本身不当然构成授权，也不免除使用者的合规责任。

##### 2.2 项目自有代码

只有由本项目贡献者原创并提交在 `scripts/`、`site/` 和 `.github/workflows/` 中的脚本、检查器、站点构建代码及 GitHub Actions 工作流，适用 [LICENSE-CODE](LICENSE-CODE) 所载 MIT License。

该代码许可明确不覆盖 AI 辅助学习手册、教材、大纲、试题、答案、解析、OCR/清洗文本、图片、表格、出版物版式、来源网站内容或其他第三方素材。文件与代码位于同一仓库，不表示它们采用相同许可。

#### 3. 内容使用与质量声明

- 仓库内容仅作为学习、检索和校对辅助，不构成官方教材、官方题库、官方答案或考试通知。
- OCR 和人工整理可能造成错字、缺页、断句、图表丢失、题序变化或答案误判。
- 回忆版试题及解析可能彼此冲突；重要场景应回到权威来源核对。
- 不得为追求“完整”而凭空补写第三方原文、图表、题面或答案；无法确认的内容保持缺失，不编造。

#### 4. 新增与修改内容的来源要求

提交第三方内容或修订现有资料时，贡献者应：

1. 确认自己有权提交，或将提交控制在适用法律及来源许可允许的范围内；
2. 在 [DATA_SOURCES.md](DATA_SOURCES.md) 中记录来源名称、可用链接或出版信息、版本及派生关系；
3. 区分来源内容与推断，不把回忆版标成官方发布；
4. 保留必要署名和来源说明，不移除权利声明或技术保护信息；
5. 无法确认来源的题面、答案或图表不要补写，保持缺失即可。

请勿提交盗版文件下载链接、访问凭据或绕过付费、技术保护的说明。源 PDF/扫描件仅限 `catalog/corpora.json` 登记为 `committed: true` 的两份已入库文件；新增源文件须先更新 `catalog/corpora.json`、`DATA_SOURCES.md` 与对应 README 并说明权利依据，再随内容一并提交。

#### 5. 勘误流程

发现 OCR、结构、来源或答案问题时，优先在仓库 [GitHub Issues](https://github.com/hongge-ai/ruankao-senior-architecture-designer/issues) 提交，标题建议使用 `【勘误】文件名：问题摘要`，并提供：

- 文件路径、章节/题号和可定位的上下文；
- 当前内容与建议修改；
- 可复核依据，例如入库 PDF 页码、OCR 片段或同一术语在相关章节中的用法；
- 问题类型：OCR 错误、清洗遗漏、底本疑误、来源缺失、答案争议或图表缺失。

维护者应优先作最小、可复核的修正。依据不足或来源间存在差异时，将判断过程和分歧写入核查记录。

#### 6. 权利人联系与下架流程

权利人或其授权代表如认为仓库内容侵犯其权利，可通过 [GitHub Issues](https://github.com/hongge-ai/ruankao-senior-architecture-designer/issues) 提交标题为 `【版权/下架请求】内容标识` 的请求；如材料包含个人信息、合同或其他敏感证据，请不要公开上传，请改用仓库的私密上报渠道（[Security 页面](https://github.com/hongge-ai/ruankao-senior-architecture-designer/security) → **Report a vulnerability**），该会话仅维护者可见，具体说明见 [SECURITY.md](SECURITY.md)。

请求宜包含：

- 请求人的姓名或机构、与权利人的关系及可联系信息；
- 被主张权利的作品或资料；
- 需要处理的仓库文件路径或精确 URL；
- 权利依据及请求的处理方式，例如补充署名、纠正来源、限制展示或移除；
- 请求人确认所提供信息真实、且有权代表相关权利人提出请求。

维护者收到信息充分的请求后，将核对涉及范围，并可在核验期间先行移除或限制有争议内容；确认后根据情况删除、替换、补充署名或恢复。为保护各方隐私，维护者可要求后续通过非公开渠道补充必要证据，但不会要求在公开 Issue 中披露身份证件等敏感信息。

本流程用于及时处理内容争议，不构成对任何一方权利或责任的预先认定，也不是法律意见。

### 贡献流程

感谢帮助校对知识库。提交前请先阅读上文「项目规范」全部内容，特别是[内容治理红线](#内容治理红线)、[教材 Markdown 清洗与校对标准](#教材-markdown-清洗与校对标准)、[内容与权利政策](#内容与权利政策)和[图表与公式处理](#图表与公式处理)。

#### 可接受的贡献

- 根据现有 PDF、OCR 文本或相关章节能够判断的 OCR 修正；
- 标题、列表、表格、代码块和题号结构修复；
- 真题来源、题量、版本差异及答案争议的可追溯补录；
- 索引、验证脚本和工作流改进；
- 与第三方原文区分、带具体回查链接的 AI 辅助学习手册；
- 在有权提交的前提下恢复必要图表。

除 `catalog/corpora.json` 登记的两份已入库源 PDF 外，不要提交其他源 PDF/扫描件；不要提交盗版下载链接、访问凭据、付费内容绕过方法，或把 AI 推测内容标成底本内容、官方题面或官方答案。

#### 内容修改流程

1. 安装 uv（[各平台安装命令](README.md#安装-uv)），按[命令](#命令)准备环境。
2. 先读 `content/INDEX.md`，再读目标语料的 `INDEX.md`；真题先读 `content/02-历年真题总索引.md`。
3. 教材清洗以现有 PDF 或 OCR 文本为底本，优先修正可判定的错误。正文用 Markdown 保存，图表用独立 SVG 保存；有疑问的位置按本文件记录。
4. 在 `DATA_SOURCES.md` 中记录来源、版本和派生关系；历史 URL 不可追溯时，不得猜测。
5. 来源冲突时保留多个版本，说明差异，不得直接拼接。
6. 提交前按[命令](#命令)运行 CI 各项检查。改动脚本时运行 ruff 检查和格式化。本地可用 `uv run --locked` 对齐 CI，发现锁文件与项目配置不一致时会报错。
7. 通过 Pull Request 提交评审，合并授权遵循[提交与协作](#提交与协作)。

#### 修改脚本依赖

主门禁的标准库限制、ruff 依赖组与配置见[命令](#命令)。修改 `pyproject.toml` 后须运行 `uv lock`，将更新后的锁文件一并提交。

#### Pull Request 要求

- 标题说明资料、章节/年份和修改类型；
- 正文列出修改文件、证据、已知限制和验证结果；
- 不混入无关格式化或大规模改写；
- 内容修改优先由另一名维护者复核；单人维护且暂无独立复核人时，可由提交者完成逐项自查，并在来源、已知限制和验证结果记录完整且自动检查通过后**提交评审**。合并授权见[提交与协作](#提交与协作)。

项目自有脚本和工作流采用 [LICENSE-CODE](LICENSE-CODE)；提交第三方内容不表示其采用该许可证。提交者应确认自己有权提交相关变更。
