# 系统架构设计师备考知识库

> 全国计算机技术与软件专业技术资格（水平）考试 · 高级资格 · 系统架构设计师

[![Knowledge Base Quality](https://github.com/hongge-ai/ruankao-senior-architecture-designer/actions/workflows/knowledge-base-quality.yml/badge.svg)](https://github.com/hongge-ai/ruankao-senior-architecture-designer/actions/workflows/knowledge-base-quality.yml)

本仓库把考试大纲、教材和历年试题整理为可检索的 Markdown，并独立维护 AI 辅助编写的核心考点精要，采用 **INDEX 索引 + 按需加载** 的方式，便于个人复习及 AI 辅助检索。正文、来源、机器清单与核查记录分层存放，每篇正文都带机器可读的文件头标签，仓库据此生成 GitHub Pages 在线学习站点。

本项目是非官方学习资料库，与考试主管机构、原作者及出版社不存在隶属或授权关系。仓库内容可能含 OCR 错误、回忆版差异和缺失图表。

## 快速开始

[在线阅读与搜索](https://hongge-ai.github.io/ruankao-senior-architecture-designer/) · [正文总索引](content/INDEX.md) · [真题练习](content/02-历年真题总索引.md) · [核心考点精要](content/03-核心考点精要/INDEX.md)

综合知识答案默认折叠。离线阅读从各语料的 INDEX 开始，真题按总索引选择首选卷。参与校对请先读[项目规范](AGENTS.md)和[质量检查](#质量检查)。

参加当期考试前，请看[机考考务与官方模拟入口](content/00-系统架构设计师考试大纲-清洗版/INDEX.md#当期考试与机考练习)。[真题练习状态](content/02-历年真题总索引.md#练习状态与-2026-年资料入口)列出待核题的使用方式和 2026 年的站外回忆版入口。

## 资料与来源

| 资料 | 阅读范围 | 回查入口 |
|---|---|---|
| [考试大纲](content/00-系统架构设计师考试大纲-清洗版/INDEX.md) | 考试说明、三科范围和题型举例 | [扫描件页码](sources/00-系统架构设计师考试大纲/README.md#大纲页码映射) |
| [系统架构设计师教程](content/01-系统架构设计师教材-清洗版/INDEX.md) | 2022 年第 2 版，20 章、119 节 | [勘误](catalog/errata.json) · [OCR 疑点](verification/教材OCR未决清单.md) |
| [历年真题](content/02-历年真题总索引.md) | 36 份首选卷，2023 下另有 A65 备选 | [版本对照](catalog/exams.json) · [待补题图](verification/待重画图表清单.md) · [争议答案](verification/真题图表与答案依据.md#争议答案) |
| [核心考点精要](content/03-核心考点精要/INDEX.md) | AI 辅助学习手册、自测和覆盖表 | [考频样本](verification/核心考点精要-考频样本.md) |

[语料清单](catalog/corpora.json)登记文档规模和底本校验值。[图表清单](catalog/figures.json)关联教材与真题的 SVG、正文图题及定位依据。[核查入口](verification/README.md)集中列出来源差异、未决问题和统计依据。

## 使用方式

1. **快速复习**：从 [核心考点精要](content/03-核心考点精要/INDEX.md) 开始，阅读速查表、易混点、自测与答题方法。排序是教学建议，不是考频或分值预测；用篇末链接回查教材，不能以手册代替全部考试范围。
2. **查大纲或教材**：先读 [content/INDEX.md](content/INDEX.md)，再进入对应语料的 `INDEX.md`；遇到可疑字词、公式或图表时，对照仓库现有 PDF 页面或 OCR 文本。
3. **做历年真题**：必须先读 [content/02-历年真题总索引.md](content/02-历年真题总索引.md)，再打开其中标注的“首选文件”；不要在两个同名来源中随机选择。自动化工具可读取 [`catalog/exams.json`](catalog/exams.json)。
4. **使用 AI**：先提供索引，再提供与问题直接相关的章节；要求 AI 区分底本内容与推断，不要让它替你裁定答案。
5. **引用或作出重要判断**：回到考试主管机构、出版社或其他权威来源复核。本仓库不提供正确性、完整性或时效性保证。

适合的使用场景包括按考点检索、章节讲解、知识串联、错题整理和论文框架练习；不适合把仓库内容直接视为官方答案或逐字可靠的教材电子版。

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

PR 质量门禁严格构建 Zensical 站点，在 Chromium 中检查首页、中文搜索、考试提示、每道综合知识题的独立折叠及教材和真题图表的辅助描述。

每次 Pages 部署成功后，`verify figure descriptions` 任务根据图表登记簿逐张核对线上图表。任务检查页面描述的关联、Chromium 无障碍树中的描述，以及线上 SVG 是否与部署提交一致。失败时，Actions 运行摘要列出图表编号、线上页面链接和失败原因。

`validate_knowledge_base.py` 检查四层目录是否齐备、正文文件头标签是否完整且唯一、各语料文档数是否与 `catalog/corpora.json` 一致、索引与本地链接、章节文件名、题量元数据、标题层级、高风险 OCR 词、真题 manifest 与两份索引的一致性、UTF-8/CRLF 字节规范，以及 uv 工具链各处版本固定值是否互相一致。`.github/workflows/knowledge-base-quality.yml` 用同一套 uv 命令执行质量门禁；检查通过不等同于内容已获考试主管机构或出版社认证。

## 勘误与反馈

发现 OCR 错误、内容缺失、来源标注问题或答案争议时，请在 [GitHub Issues](https://github.com/hongge-ai/ruankao-senior-architecture-designer/issues) 写明文件路径、位置和可回查的判断依据，例如底本页码、OCR 片段或相关上下文。权利人或其授权代表提出下架、署名或许可相关请求时，请按 [AGENTS.md 的「内容与权利政策」](AGENTS.md#内容与权利政策)中的流程联系维护者；不要在公开 Issue 中提交身份证件、合同等敏感材料。
