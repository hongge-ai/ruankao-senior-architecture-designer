# 00-系统架构设计师考试大纲（来源层）

本目录放置考试大纲的**源 PDF**。该文件已按 2026-09 治理决定随仓库入库；
仓库中的副本必须与本页登记的字节数、SHA-256 逐字节一致（校验器复核）。

## 已入库文件

| 文件名 | 大小 | SHA-256 |
|---|---:|---|
| `系统架构设计师考试大纲.pdf` | 10,346,226 字节 | `3a25e4530acd65fe12963985b4c09e61b5fb6db53c81dc3d766d1abe3b51d5ca` |

机器可读版本见 [catalog/corpora.json](../../catalog/corpora.json) 的 `outline.source`。

## 已知事实与限制

- 共 **69 页**，整页扫描图像，**没有文本层**：无法直接抽取文字，任何正文都必须经 OCR。
- 清洗稿见[考试大纲索引](../../content/00-系统架构设计师考试大纲-清洗版/INDEX.md)。
- 该 PDF 由 pdf-lib 重新导出，不是出版社电子版。
- 本文件已归档到维护者私有仓库
  [ruankao-senior-architecture-designer-sources](https://github.com/hongge-ai/ruankao-senior-architecture-designer-sources)
  的 `00-系统架构设计师考试大纲.pdf`，固定提交号见
  [DATA_SOURCES.md](../../DATA_SOURCES.md) 的「源 PDF 私有归档清单」。

## 使用方式

克隆仓库后即可用该 PDF 做人工比对；文件由 `.gitignore` 的 `!` 反选放行，
对应关系登记在 [catalog/corpora.json](../../catalog/corpora.json) 的 `outline.source`。
不要提交其他 PDF、扫描页图或其下载链接，理由见 [AGENTS.md 的「内容与权利政策」](../../AGENTS.md#内容与权利政策)。

## 大纲页码映射

物理页 1、2 和 69 无印刷页码，3–4 使用罗马数字 I–II。物理页 5–68 对应阿拉伯数字印刷页码加 4，以页脚为准。

| 清洗稿 | 物理页范围 |
|---|---|
| `00-前言.md` | 2–4 |
| `01-相关文件.md` | 5–19 |
| `02-考试说明.md` | 20–21 |
| `03-考试科目1-综合知识.md` | 21（下半）–55（上部） |
| `04-考试科目2-案例分析.md` | 55（中部）–64 |
| `05-考试科目3-论文.md` | 65–66（上部） |
| `06-题型举例.md` | 66（下部）–68 |
| （封底，无正文） | 69 |
