# 数据来源与可追溯性

## 1. 说明

本文件记录当前仓库能够证实的出版信息、文件派生关系和来源缺口。它描述“资料从哪里来、经过了什么整理”，不表示来源内容已获公开再许可，也不构成对题面、答案或解析正确性的认证。

第三方内容的使用边界见 [AGENTS.md 的「内容与权利政策」](AGENTS.md#内容与权利政策)。

## 2. 出版物来源

| 资料 | 可证实的书目信息 | 仓库内文件 | 派生与状态 |
|---|---|---|---|
| 《系统架构设计师考试大纲》 | 全国计算机专业技术资格考试办公室编；清华大学出版社；2022 年 11 月出版，仓库来源记录注明 2023 年 1 月重印；ISBN `978-7-302-62003-7` | 来源说明见 [`sources/00-系统架构设计师考试大纲/`](sources/00-系统架构设计师考试大纲/README.md)；正文为 [`content/00-系统架构设计师考试大纲-清洗版/`](content/00-系统架构设计师考试大纲-清洗版/INDEX.md) | 清洗稿按原书前言、卷首文件材料、考试说明、三科目考试范围及独立题型举例拆分，由扫描件 OCR 后人工清洗整理 |
| 《系统架构设计师教程》 | 叶宏主编；清华大学出版社；2022 年 11 月第 2 版；ISBN `978-7-302-61992-5` | 来源说明见 [`sources/01-系统架构设计师教材/`](sources/01-系统架构设计师教材/README.md)；正文为 [`content/01-系统架构设计师教材-清洗版/`](content/01-系统架构设计师教材-清洗版/INDEX.md) | 清洗稿共前言和 20 章（按原书“节”拆为 119 个文件），由 OCR 重建文本 PDF 派生，经人工清洗整理 |

教材版次以清洗稿 [前言](content/01-系统架构设计师教材-清洗版/前言.md) 中的 CIP 数据和版次记录为依据：该资料是 **2022 年第 2 版**，不是第 4 版。

### 当前持有的源 PDF（大纲为扫描件；教材为 OCR 重建文本）

两份源 PDF 已按 2026-09 治理决定随仓库入库（`catalog/corpora.json` 标 `committed: true`，`.gitignore` 以 `!` 反选放行；其余 `*.pdf` 仍默认忽略）。下表为入库文件的事实；同样的事实以机器可读形式写在 [`catalog/corpora.json`](catalog/corpora.json) 中，质量门禁会断言两处校验值一致并逐字节复核实际文件。

| 资料 | 入库路径 | 字节数 | 页数 | 文本层 | SHA-256 |
|---|---|---:|---:|:---:|---|
| 考试大纲 | `sources/00-系统架构设计师考试大纲/系统架构设计师考试大纲.pdf` | 10346226 | 69 | 无 | `3a25e4530acd65fe12963985b4c09e61b5fb6db53c81dc3d766d1abe3b51d5ca` |
| 教材 | `sources/01-系统架构设计师教材/系统架构设计师教程(第2版).pdf` | 10838527 | 720 | 有 | `0f626f487a7a171161dcef4aa48af0bf6c7e6e02f385dcf03222a98b91fc02f5` |

大纲文件是整页扫描图像；**教材文件的主体不是整页扫描图像**：它由 pdf-lib 于 2026-09-21 重新导出，正文页为「页面尺寸背景栅格图（插图线条/页角装饰）+ OCR 文本层重排版」，页面渲染文字即 OCR 文本层本身；但 **23 页整页覆盖，9 页仅局部覆盖**（第 10 章的六处均为整页覆盖），第 9 页目录为唯一无文本层的纯扫描图。页面结构与图像覆盖的核查记录见 [verification/源文件身份核查-教材PDF为OCR重建文本.md](verification/源文件身份核查-教材PDF为OCR重建文本.md)。已核实的页面事实：

- 教材覆盖印刷页 3—712，20 章的起始页由页眉推导并与书内目录逐条核对一致；**印刷页 403—404 不在该 PDF 中**，其余印刷页连续。该缺口正落在上篇末（第 11 章止于 402）与下篇首章（第 12 章始于 405）之间，位置与「下篇分隔页 + 其背面空白页」吻合，判断不涉及正文缺失——原页不在手，此为结构推断而非核实结论。各章印刷页范围记在章目录 `INDEX.md` 的 `source_pages` 标签里。

- 119 个节的印刷页范围（各节文件的 `source_pages`）同样由页眉推导：全书 720 页中 686 页有可读页眉，与「物理页 − 印刷页 = 9（物理页 ≤ 411）/ 7（物理页 ≥ 413）」的线性模型零分歧，据此补全其余 34 个无页眉页（章首页与篇分隔页）；再把 119 个节标题在页文本中做去空白去标点的行首前缀匹配，119 个全部唯一命中。同一印刷页承载相邻两节正文时，两节的 `source_pages` 会共用该页，属正常现象。

- 大纲按入库 69 页扫描件的物理页复核。正文单元的现行页码参见[大纲页码映射](sources/00-系统架构设计师考试大纲/README.md#大纲页码映射)。

教材勘误和图表直接按登记的页码、图题与说明回查。涉及模型版本、论文、组织、产品沿革及案例图表的外部资料，逐项出处和采用范围见[教材 OCR 修订依据](verification/教材OCR修订依据.md)。对照术语或技术规范时，如需复查早期引用的外部资料，可在[固定版本的来源明细](https://github.com/hongge-ai/ruankao-senior-architecture-designer/tree/e8e226fb898c4164f0fb8e86c3952d5a7b70333d/verification)按章和原文检索 sources 字段。外部资料仅作旁证，不能据此推定纸书字形。

2026-12-21 核对的教材术语、史实和案例图表主要依据以下资料。

- 第 1 章对照 Naur、Randell 编《Software Engineering》（1968 年会议，1969 年出版）与 Buxton、Randell 编《Software Engineering Techniques》（1969 年会议，1970 年出版），采用[会议报告电子版](http://homepages.cs.ncl.ac.uk/brian.randell/NATO/)中的术语实例。Royce 父子和 WWISA 对照 [Kruchten 等 2006 年历史综述的授权译文](https://osp.ru/os/2006/03/1156577)、[Kogut 与 Clements 的参考文献](https://www.sei.cmu.edu/documents/232/1994_019_001_30085.pdf)和 [Pearson 2003 年出版的企业架构著作](https://www.informit.com/store/practical-guide-to-enterprise-architecture-9780131412750)。
- [Prowell 等的净室软件工程著作](https://www.informit.com/store/cleanroom-software-engineering-technology-and-process-9780201854800)与 [SEI 净室参考模型](https://www.sei.cmu.edu/documents/1159/1996_005_001_16502.pdf)用于核对 IBM 微码和美国陆军案例。SEI 的[架构研究展望](https://www.sei.cmu.edu/library/coming-attractions-in-software-architecture/)和 [ATAM 技术报告](https://www.sei.cmu.edu/library/atam-method-for-architecture-evaluation/)用于核对第 8 章的预测时间和架构介绍要求。
- 第 9 章按欧盟 [CORDIS 项目档案](https://cordis.europa.eu/project/id/1515)核对 SPMMS。ANSI/IEEE Std 729-1983 [书目](https://books.google.com/books/about/IEEE_standard_glossary_of_software_engin.html?id=vZ6nXwAACAAJ)及[国家标准平台](https://std.samr.gov.cn/gb/search/gbDetailed?id=71F772D7C196D3A7E05397BE0A0AB82A)仅确认批准日期和版本沿革。
- [世界经济论坛与中国信通院的数字孪生城市报告](https://www.caict.ac.cn/english/research/rs/202205/P020220510494346383935.pdf)和[清华大学出版社样章](https://www.tup.tsinghua.edu.cn/upload/books/yz/097964-01.pdf)用于核对第 11 章城市数字孪生定义中 resilience 的译法。
- 中国信息物理系统发展论坛《信息物理系统白皮书（2017）》（2017 年 3 月 1 日）第 4.2.4 节，印刷页 53、56，用于核对企业用户与工业产品的关系及“单调角色”原词。
- 第 12 章按香农 [1948 年论文勘正重印本](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)第 6、12 节核对信息与不确定性的关系。管理信息系统规划对照 [Steffensen 的论文](https://archive.org/stream/DTIC_ADA246527/DTIC_ADA246527_djvu.txt)、[Wetherbe 的出版目录](https://www.depts.ttu.edu/rawlsbusiness/people/faculty/isqs/james-wetherbe/documents/jim_wetherbe_cv.pdf)与[希赛解析](https://www.educity.cn/tiku/352043.html)。
- 第 17 章按 [IAB 声明](https://www.iab.org/2016/11/07/iab-statement-on-ipv6/)与[2022 年国内 IPv6 部署统计](https://paper.people.com.cn/rmrbhwb/html/2022-08/29/content_25936591.htm)核对协议共存的适用背景。智能电网事件触发消息按 [3GPP TR 22.891 V14.2.0](https://www.3gpp.org/ftp/Specs/archive/22_series/22.891/) 表 5.1-1 核对单向传输时延。矩形组网对照[邓世友 2011 年文章](https://blog.sina.com.cn/s/blog_61bd83dc0100vuoj.html)表 3。
- [张逸的 PetShop 架构分析](https://www.cnblogs.com/wayfarer/archive/2006/04/14/375382.html)、[InfoQ 对同程旅行彭涛的访谈](https://www.infoq.cn/article/4hvcpzwmbgsubyongzju)、阿里云的[申通](https://developer.aliyun.com/article/765558)和[特步](https://developer.aliyun.com/article/771012)案例，用于核对图 13-18、14-5、14-7、14-9、14-10 的同位标签。Matyashovskyy 的 [DZone 文章](https://dzone.com/articles/lambda-architecture-with-apache-spark)所附[管道图](https://dz2cdn1.dzone.com/storage/temp/3361695-modern-pipeline.png)仅用于识别图 19-3 中三个文件图标的 CSV 格式。
- 表 16-2 对照[西门子回顾](https://blogs.sw.siemens.com/embedded-software/2018/01/04/james-f-ready-rip/)、[开放手机联盟成立公告](https://www.openhandsetalliance.com/press_110507.html)及 [2014 年报道的 IDC 季度出货量](https://mobilesyrup.com/2014/02/12/idc-says-android-had-78-1-of-the-q4-market-share/)。后者用于给出 78.1% 的可核统计口径，教材未注明数据来源。

### 源文件与可追溯性限制

- 教材各章、各节 `source_pages` 记录的是**印刷页**（书上印的页码）。大纲按前述 PDF 物理页映射定位。

- 仓库未保留 OCR 工具版本、命令、参数、页级校验值或完整处理日志，因此无法仅凭当前提交复现全部提取过程。

- 教材按实际扫描覆盖范围核对字形，其余位置参考 OCR 文本和上下文。[勘误依据](catalog/errata.json)和[待核事项](verification/README.md)分开维护。

- 教材正文引用的 343 幅图表已依据入库 PDF 整理为独立 SVG，并登记于[图表登记簿](catalog/figures.json)。现有底本无法支持整体结构的位置保留图题与正文说明。

- “清洗版”是基于 OCR 文本的派生版本，不是出版社修订版或官方电子版。

### 公布的源 PDF 与许可依据

两份 PDF 的登记记录支持文件身份和完整性核对。当前公开仓库未记录可核验的权利人授权，亦未记录其他允许公开再分发整份 PDF 的具体依据。出版社的书目页面可用来核对书名、版次与 ISBN。查阅出版信息见[考试大纲](https://www.tup.tsinghua.edu.cn/booksCenter/book_09190401.html)和[教材第 2 版](https://www.tup.com.cn/booksCenter/book_09190101.html)。权利人联系与处理流程见 [AGENTS.md](AGENTS.md#内容与权利政策)。

### 源 PDF 私有归档清单

当前入库的两份 PDF 可按以下文件名和校验值回查维护者的[私有归档](https://github.com/hongge-ai/ruankao-senior-architecture-designer-sources/tree/ec48c6382ae94d41969905ab4f5c9191e9bafd7c)。

| 归档文件 | SHA-256 |
|---|---|
| `00-系统架构设计师考试大纲.pdf` | `3a25e4530acd65fe12963985b4c09e61b5fb6db53c81dc3d766d1abe3b51d5ca` |
| `01-系统架构设计师教程(第2版).pdf` | `0f626f487a7a171161dcef4aa48af0bf6c7e6e02f385dcf03222a98b91fc02f5` |

## 3. 历年试题来源

仓库的历年试题不是一套来源单一、经官方认证的数据集。目前存在三层材料：

| 目录 | 数量 | 来源与用途 | 已知限制 |
|---|---:|---|---|
| `sources/02-历年真题/` | 33 份 | 早期纳入的本地题面与解析材料 | 文件级原始 URL/取得日期大多未记录；部分文件带“软考达人-回忆版/解析”等来源痕迹 |
| `sources/02-历年真题(补充)/` | 20 份 | 后续纳入的补充题面与解析材料 | 与前一目录有同名但内容不同的文件；不能仅凭目录名判断哪份更可靠 |
| `content/02-历年真题-清洗版/` | 37 份 | 36 份标准名 canonical 覆盖全部唯一试卷，另有 2023 年下半年综合知识 A65 独立备选 | 不是官方标准题库或官方答案 |

按“年份 + 场次 + 科目”去重，当前两组本地材料覆盖 36 份试卷，36 份均已有标准名首选稿（36/36）；清洗目录连同 A65 独立备选共有 37 份正文。两个来源目录共有 53 份正文，其中 17 组同名文件内容不同；处置方式是全部保留为独立版本，不应随机加载或自动混并。应通过 [content/02-历年真题总索引.md](content/02-历年真题总索引.md) 选择首选文件；机器可读的对应清单与逐版本来源路径位于 [`catalog/exams.json`](catalog/exams.json)。

对尚未保存精确 URL、作者、发布时间或访问日期的材料，不追溯性地猜测来源；后续找到证据时再补录。2023 年下半年综合知识的 A、B 两个回忆版是相互独立的题目序列，“B 版首选”只表示当前结构更完整，不表示其获得考试主管机构认证。

2016—2024 年首选整理卷按同一流程逐年编排，逐项对应登记来源。现有来源缺口、公开同场旁证和编排前后题号见[真题逐年清洗记录](verification/README.md#真题逐年清洗记录)。

2025 年六份首选整理卷沿用 manifest 登记的本地原始版与补充版作为底本。公开考生回忆、题库及技术资料用于核对题目归属、版本差异或答案依据，网页出处、核查日期及具体用途见[2025 年真题编排与核查记录](verification/2025年真题编排与核查记录.md)。

2026 年上下半年回忆版网页和当前入库状态见[2026 年真题来源核查](verification/2026年真题来源核查.md)。

题图依据出版社样章、公开题页和注明版本的 PDF 绘制。详见[题图底本与答案差异](verification/真题图表与答案依据.md)。

2026-12-21 核对豆萁程序员 [2017 年下午卷](https://ebook.qicoder.com/%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E8%AE%BE%E8%AE%A1%E5%B8%88/notes/201711%E6%9E%B6%E6%9E%84%E4%B8%8B%E5%8D%88%E7%9C%9F%E9%A2%98.html)、[上午卷](https://ebook.qicoder.com/%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E8%AE%BE%E8%AE%A1%E5%B8%88/notes/201711%E6%9E%B6%E6%9E%84%E4%B8%8A%E5%8D%88%E7%9C%9F%E9%A2%98.html)和 [2020 年案例卷](https://ebook.qicoder.com/%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E8%AE%BE%E8%AE%A1%E5%B8%88/notes/2020%E6%9E%B6%E6%9E%84%E4%B8%8B%E5%8D%88%E6%A1%88%E4%BE%8B%E9%A2%98.html)、[上午卷](https://ebook.qicoder.com/%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E8%AE%BE%E8%AE%A1%E5%B8%88/notes/2020%E6%9E%B6%E6%9E%84%E4%B8%8A%E5%8D%88%E9%A2%98.html)。2017 年据图复原并补录部分参考答案，2020 年据案例图复原 FACE，与[希赛案例题](https://www.educity.cn/tiku/60008689.html)互证。[希赛分页题](https://www.educity.cn/tiku/60008694.html)用于核对查表路径及答案，示意图以首选卷题干和页表为准。

2026-12-21 另核对下列图文。各题的版本差异和采用范围见对应年度核查记录。

- [希赛 2015 年试题三](https://www.educity.cn/rk/1786969.html)只作恢复块同题对照。[医院效用树](https://ruankaodaren.com/info/601d27d6bb5c11efba330c42a13201a6.html)只核题面，不能确认年份和六空答案。
- 2024 年上半年使用 beingod0 的[访客回忆](https://blog.csdn.net/beingod0/article/details/139228143)、[车载回忆](https://blog.csdn.net/beingod0/article/details/139226411)及[另一访客图预览](https://github.com/xxlllq/system_architect/blob/9e64d3d3ced55fafc2b4feac59d326538694d4f1/%E9%A1%B9%E7%9B%AE%E5%9B%BE%E7%89%87/2024%E5%B9%B4%E7%B3%BB%E7%BB%9F%E6%9E%B6%E6%9E%84%E5%B8%88%E8%80%83%E8%AF%95%E7%A7%91%E7%9B%AE%E4%BA%8C%E6%A1%88%E4%BE%8B%E5%88%86%E6%9E%90%E7%9C%9F%E9%A2%98%E5%8F%8A%E8%A7%A3%E6%9E%90.jpg)。后者与同版培训整理稿物理第 23 页图形一致。
- 2024 年下半年对照软考诸葛老师的[案例回忆图](https://jishuzhan.net/article/1900600614273495041)、[后期 Web 图](https://i-blog.csdnimg.cn/direct/666a184c097c4f8981ef8474b762041b.png)与[另一份故障树文字答案](https://www.cnblogs.com/yangykaifa/p/19328433)。另据[里斯本大学课程图](https://web.tecnico.ulisboa.pt/~joaofernandoferreira/2021/SoftSpec/jff/img/diag-fault-tree2.png)翻译故障树，单列在解析中。
- 2025 年上半年题图取自[梦回大唐的回忆卷](https://www.cnblogs.com/BitX/p/19045006)，另核对[智能体开发者社区回忆版](https://adg.csdn.net/694de2b65b9f5f31781ad631.html)；下半年餐饮题图取自[希赛第四题](https://m.educity.cn/tiku/60494187.html)。
- 计算机技术与软件专业技术资格考试研究部编、清华大学出版社出版的[《系统架构设计师2016至2020年试题分析与解答》](https://www.tup.tsinghua.edu.cn/bookscenter/book_09377701.html)（2021 年 12 月，ISBN 9787302589631）和[《系统架构设计师2018至2022年试题分析与解答》](https://www.tup.tsinghua.edu.cn/booksCenter/book_10321101.html)（2024 年 10 月，ISBN 9787302674269）。目录用于定位 2019 下半年上午卷，公开样章均未覆盖该卷。
- 综合知识对照[码农卿哥](https://blog.csdn.net/qq_36268452/article/details/146291127)和 [ProcessOn](https://www.processon.com/view/6732ec25be9d2e22e510e6ad) 的 2024 下半年回忆，以及[尚大教育](https://cloud.tencent.com/developer/news/2604467)和[小志](https://blog.csdn.net/li1325169021/article/details/148701484)的 2025 上半年回忆。仅核对建模、效用树、治理框架和半双工题的选项差异。2025 下半年 PKI 题另用 [Deniro Lee 的笔记](https://blog.csdn.net/deniro_li/article/details/108892916)比较分类术语，未用于选定答案。

## 4. AI 辅助学习手册

`content/03-核心考点精要/`（[索引](content/03-核心考点精要/INDEX.md)）是依据仓库已登记语料和公开技术资料编写的学习摘要。来源形式为 Markdown，派生类型为 `ai-assisted`；不是扫描件转录、教材修订版、官方考点、官方答案或考试通知。

系列已形成 11 篇手册，涵盖架构设计与评估、软件工程、数据库、分布式系统、安全与可靠性等知识专题，以及案例分析、论文训练和大纲与教材覆盖导航。各篇及对应回查范围见[核心考点精要索引](content/03-核心考点精要/INDEX.md)和[大纲与教材考点覆盖表](content/03-核心考点精要/11-大纲与教材考点覆盖表.md)。记忆口诀、工程补充、自编练习和答题模板单独标明为教学内容，不声称逐字出自教材。

本系列按公共考试范围组织；复习优先级依据跨科目应用价值、知识依赖和明确限定范围的样本考频，不代表未来分值预测。逐题归类与计数见[2023 年起考频样本记录](verification/核心考点精要-考频样本.md)。此次整理未重新对照扫描件开展独立事实核查，不修改第三方清洗稿，也不沿用其盲核结论作为手册认证。

没有新增第三方原始材料，`catalog/corpora.json` 中 `study.source_roots` 为空；各篇直接链接已有清洗正文供回查。AI 整理不改变引用内容的权利，本系列不适用代码 MIT 许可，未取得或记录单独的公开再许可，不推定可自由再分发。

## 5. 后续来源记录标准

新增资料或进行实质校对时，应尽量在本文件中记录：

1. 来源名称、作者/发布机构、出版者或网站；

2. 版本、版次、发布时间、ISBN 或其他稳定标识；

3. 精确 URL 与访问日期，或合法取得的本地资料描述；

4. 本文件与来源的关系：OCR 原始稿、清洗稿、转录、摘要、回忆版或人工解析；

5. 已知缺失项与来源冲突；

6. 公开再分发所依据的许可或授权；若未知，应明确写“未记录/待确认”，不得推定为可自由使用。

源 PDF/扫描件原则上不入库，当前仅 `catalog/corpora.json` 登记为 `committed: true` 的两份源 PDF 按 2026-09 治理决定例外入库，且必须与本文件及该清单的校验值逐字节一致；其余来源可在有权保存的前提下保留本地证据，并在仓库中记录足以复核的书目信息、页码和校验值。源 PDF 如需异地备份，应归档到维护者名下的私有仓库并在本文件记录固定提交号与逐文件校验值（见第 2 节“源 PDF 私有归档清单”）。

学习手册的各篇通过篇末链接回查对应教材章节；工程补充参考 PostgreSQL 事务隔离官方文档、Redis 持久化与复制官方文档，以及 Gilbert 与 Lynch 的 CAP 论文。标准与专利摘要参考市场监管总局《标准化法》、国家知识产权局《专利法》公开文本。具体网址置于相关段落，核对日期为 2026-10-11；这些网页引用未作为原始文件入库。教材版本知识与工程补充、现行规则分别说明，不以新规则反向改写历史试卷。

2023 年起考频采用 `catalog/exams.json` 登记的全部对应首选卷，2023 年下半年 A65 独立备选不计入。逐题归类见[考频记录](verification/核心考点精要-考频样本.md)。大纲逐项与教材逐节覆盖映射见[覆盖表](content/03-核心考点精要/11-大纲与教材考点覆盖表.md)，现行来源和段落的机器映射见 `verification/`；其状态是人工教学判断，不能作为教材校对或官方认证结论。工程补充引用 OMG 的 MDA 说明和 Redis 锁文档；软件权利部分明确区分国家版权局公开的 2001 年条例页面与现行适用核查，均在段落旁保留链接。

03 标准化补充另引用 ISO 制定阶段、阶段代码及机构介绍、ISO/IEC 信息通信说明和 ITU 机构介绍（访问于 2026-10-11），具体链接见 09；仅用于辅助教学，不复制标准全文，不声明完整覆盖标准条款。
