# 源文件身份核查——教材 PDF 是 OCR 重建文本，不是整页扫描图像

- 核查对象：`sources/01-系统架构设计师教材/系统架构设计师教程(第2版).pdf`（720 页，10,838,527 字节，SHA-256 `0f626f487a7a171161dcef4aa48af0bf6c7e6e02f385dcf03222a98b91fc02f5`）
- 对照对象：`sources/00-系统架构设计师考试大纲/系统架构设计师考试大纲.pdf`（69 页，真实整页扫描件）
- 方法：只检查 PDF 对象结构与页面渲染结果；纸书字形以实际扫描覆盖为依据。

## 结论

**入库教材 PDF 的主体是 OCR 重建文本，不是整页扫描图像。** 多数正文页由「页面尺寸的背景栅格图（只保留插图线条与页角装饰）+ 以 SimSun / SimHei / TimesNewRomanPSMT / KaiTi 字体重新排版的 OCR 文本」组成；页面渲染所得的文字，就是可抽取的 OCR 文本层本身。**正文页中有 23 页是整页扫描覆盖，另有 9 页仅局部覆盖。** 扫描证据以图像对象中可直接目读的区域为准。

重建文字页用于校对可读文本。纸书字形的认定以实际扫描覆盖为依据。大纲作为整页扫描件直接比对页面图像。

## PDF 身份与页面结构

- 元数据的 `/Producer` 和 `/Creator` 均为 `pdf-lib`，创建与修改时间均为 `D:20260921063853Z`。
- 全书 720 页，719 页可抽取文字，仅第 9 页无文字。
- **整页扫描覆盖（23 页）**：物理 23、112、129、163、168、238、240、294、295、316、317、319、341、342、344、373、374、375、468、469、564、706、708。
- **局部覆盖（9 页）**：物理 165、173、224、234、235、237、239、464、657。仅取局部对象中可辨的内容为扫描证据。
- 抽查物理页 1、101、201、301、339、340、361、362、371、377、501 等：每页资源中只有 1 个页面尺寸的 `/Image` XObject（约 774–844 × 991–1002 px）与若干字体（SimSun、SimHei、TimesNewRomanPSMT、KaiTi）；页面内容流先 `Do` 该图，再用 `BT … Tf … TJ` 绘制正文。
- 物理页 9（目录页）：只有 1 个 790×1002 的 `/Image`，无字体、无文字；该图就是整页目录扫描件。

### 扫描对象的覆盖范围

- 逐页核对图像对象的绘制边界与页面边界，单独解码后目读。以对象占用区域核对是否覆盖整页。可用 PyMuPDF 的 Page.get_image_info(xrefs=True) 取得 bbox 和 xref，再用 Pixmap(document, xref) 单独查看对象，无需读取文本层。例如物理 657 的页框约为 511 × 650 pt，对象 7551 仅位于 (116, 192) 至 (386, 401) pt，含图 18-13 及图题。全页尺寸的背景对象 7550 不含周边正文。物理 564 的后绘对象 6444 则覆盖全页，可直接核对 RMS 图文。
- 证据样例（第 10 章）：
  - 物理 373（印刷 364）：`ImX2` 为整页扫描，显示表 10-3 表头「L | talalE | totalN」；`talalE` 是扫描页上的实际印刷，不是文本层抽取误识。
  - 物理 375（印刷 366）：`ImX2` 显示表 10-4 行名「RcmoteApplication」「RcmotcInterface」以及 DB、Browser 两行；同表其余行「RemoteDB」「LocalDB」拼写正常。
  - 物理 374（印刷 365）：`ImX2` 显示公式与表 10-3 续表，含 `NIC(S)`、`totalN` 等；文本层有 `NC(S)`、`totaIN` 等抽取差异。
- 影响：上述覆盖区域内可见的文字/表格/公式可回到扫描图核对；`tb-0150`、`tb-0151`、`tb-0152` 三条第 10 章 errata 因此获得扫描证据并保留 `noted`。其余页面的「印面」仍只是 OCR 文本，不能主张原书如此。

## 重建页的文字与 OCR 文本

以第 10 章为例，下列字符串同时出现在页面渲染图与 `extract_text()` 中（即渲染图不是独立于文本层的扫描图像）：

| 位置 | 渲染图与文本层一致的内容 | 说明 |
|---|---|---|
| 物理 372（印刷 363） | `Rcgion of Quiescence` | 清洗稿作 `Region of Quiescence`，据上下文与通用术语校对 |
| 物理 354（印刷 345） | `Java Managemente Extension`、首处 `EIB`、后文 `EJB` | 清洗稿作 `Management`/`EJB`，据同页写法和 Java 术语校对 |
| 物理 373（印刷 364） | 表 10-3 表头 `talalE` | 按同页说明与续页公式校为 `totalE`（tb-0150） |
| 物理 375（印刷 366） | 表 10-4 行名 `RcmoteApplication`、`RcmotcInterface` | 表 10-4 SVG 采用同章组件的正写 `RemoteApplication`、`RemoteInterface`（tb-0151） |
| 物理 360（印刷 351） | 序列 `A。，A?，A?，…，An`（下标位为「。」「?」「;」等） | 清洗稿补全为 `A0, A1, A2, …, An` |
| 物理 359（印刷 350） | 原则 13 度量方案 `RCP=ICDP//DP\|`；原则 14 DDT 公式 `TI=1-DDT，其中 DDT=依赖的技术集合用到的技术合集\|` | 清洗稿作 `RCP=\|CDP\|/\|DP\|`；DDT 公式的残缺符号未补写 |
| 物理 360（印刷 351） | 原则 18 度量方案 `RNR=\|ANR//NR\|` | 清洗稿作 `RNR=\|ANR\|/\|NR\|` |
| 物理 359（印刷 350） | 原则 17 度量方案 `EQI Q`（I 与 Q 之间 16 px 零墨） | 清洗稿保留可见的字样，公式关系待核 |

上表左列 `Rcgion`、`Managemente`、`ICDP//DP|`、`ANR//NR|`、`A?` 等出现在 OCR 文本页，是典型的 OCR 缺字/误识形态，不是已核实的原书排印；但 `talalE`（物理 373）与 `Rcmote`/`Rcmotc`（物理 375）位于整页扫描覆盖页，是扫描页上的实际印刷（见上文扫描对象），不属于 OCR 误识。

## 背景栅格图

抽查并导出页面背景图：

- 物理 340：除页角两块灰色装饰外为纯白，正文（10.1.2 及 10.2 开头）完全不在图中。
- 物理 343：除页角装饰外为纯白。
- 物理 364：只有图 10-10、图 10-11 的线条（方框、箭头、圆柱），图中没有任何中文标签。
- 物理 9：整页目录扫描件，唯一无文本层页；它不属于上述 32 页覆盖页。

因此：**插图线条来自背景栅格图（原书图形），正文文字与图内标签来自 OCR 文本层**。图表拓扑可以继续参照背景图核对，但标签文字同样带有 OCR 不确定性。

## 大纲 PDF

`系统架构设计师考试大纲.pdf` 抽查物理页 1、10、35、69：每页只有 1 个约 1216–1281 × 1749–1820 的整页 `/Image`，无字体、无文本层、`extract_text()` 为空；是普通整页扫描图像。

## 使用范围

- 纸书字形以实际覆盖该字位的扫描对象为依据。OCR 重建页可辅助修正转写，图的可确认拓扑可与原背景栅格线条核对。字词、公式和图表细节无法判定时，记录在[教材 OCR 未决清单](./教材OCR未决清单.md)。
- [勘误登记簿](../catalog/errata.json)逐条记录清洗稿采用的写法、入库 PDF 页码与裁决证据。[图表登记簿](../catalog/figures.json)逐条关联图题、资产和复核记录。
- `catalog/corpora.json` 的 `blind_checked_chapters` 用于约束同父标题重号，校对覆盖和证据类型见[教材逐章核查结果](./README.md#教材逐章核查结果)。

## 复现方法

```bash
# 元数据与页面结构
uv run --no-project --with pypdf --with pillow python - <<'PY'
from pypdf import PdfReader
r = PdfReader('sources/01-系统架构设计师教材/系统架构设计师教程(第2版).pdf')
print(r.metadata)
for idx in (1, 9, 340, 361, 364):
    p = r.pages[idx-1]
    print(idx, [(im.name, im.image.size) for im in p.images],
          list(p['/Resources'].get('/Font', {})),
          len(p.extract_text() or ''))
PY

# 页面渲染（pypdfium2）：渲染出的文字与 extract_text 一致
uv run --no-project --with pypdfium2 --with pillow python -c "
from pathlib import Path
import pypdfium2 as pdfium
Path('tmp').mkdir(exist_ok=True)
pdf = pdfium.PdfDocument('sources/01-系统架构设计师教材/系统架构设计师教程(第2版).pdf')
pdf[360].render(scale=4800/595).to_pil().save('tmp/p361.png')"
```

## 限制

- 真实扫描件/纸书不在手，无法判断原书各处的真实文字；本记录只否定「该 PDF 可作扫描件证据」，不对原书内容下任何新结论。
- 教材 PDF 的物理页与印刷页映射（页眉推导）仍可作页码参考，但页眉本身也来自 OCR 文本层。
- 本记录不修改任何 `content/` 正文、`catalog/errata.json` 条目或 `catalog/figures.json` 条目；只更正来源描述并登记待重核范围。

## 相关文件

- [sources/01-系统架构设计师教材/README.md](../sources/01-系统架构设计师教材/README.md)
- [DATA_SOURCES.md](../DATA_SOURCES.md)
- [catalog/corpora.json](../catalog/corpora.json)
- [AGENTS.md](../AGENTS.md)
- [verification/README.md](./README.md)
