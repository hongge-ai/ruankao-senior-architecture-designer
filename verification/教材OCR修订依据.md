# 教材现行 OCR 修订依据

以下列出词句、公式或图表可据入库教材定位的修订。仍需核对的问题见[教材 OCR 未决清单](./教材OCR未决清单.md)。

## 术语、版本与史实

下表页码指入库教材物理页。外部文献按各自标注的页码或章节定位，核对日期为 2026-12-21。

| 编号 | PDF 物理页 | 处置依据 |
|---|---:|---|
| ch1a-038 | 18 | [首届 WICSA 论文集](https://link.springer.com/book/10.1007/978-0-387-35563-4)标明 1999 年 2 月。[IFIP 公报第 36 期](https://www.ifip.org/images/stories/ifip/public/Archive/Bulletins/bullno36.pdf)物理页 39 将软件架构工作组列为 WG 2.10，成立于 2000 年。协会名称另待核。 |
| ch2b-031 | 64 | SEI [软件 CMM 1.1 技术报告](https://www.sei.cmu.edu/documents/1093/1993_005_001_16214.pdf)封面及物理页 10 说明 1.1 版报告日期与 1.0 版发布时间，排除 1994 年才共同开发的说法。[CMMI 报告](https://www.sei.cmu.edu/documents/669/2001_005_001_13913.pdf)前言第 v 页区分国防部、NDIA 系统工程委员会的支持与各方联合开发，限于 CMMI 项目。 |
| ch5a-039 | 194 | [Paulk 的软件 CMM 论文](https://www.se.rit.edu/~swen-256/resources/cmm-small.pdf)物理页 3 明列 1.1 版的 18 个关键过程域、52 个目标和 316 项关键实践。前两项与本段一致，“3168种关键时间”按第三项恢复，数据不适用于后文的 CMMI。 |
| ch6a-055 | 233 | [Childs 1968 年论文](https://archive.org/stream/DTIC_AD0677053/DTIC_AD0677053_djvu.txt)第 X 节 Examples，印刷页 31–32，说明在 IBM 7090 上运行两个例子。只恢复实例运行环境，不推定完整系统的实现范围。 |
| ch9r2a-022 | 318 | [ESA PSS-01-21 第 2 版](https://ecss.nl/wp-content/uploads/2019/04/ESA-PSS-01-21_Issue2(April1991).pdf)（1991 年 4 月）附录 A 印刷页 22 的 OPERATIONAL PROFILE 条目以时间分布或可能输入范围内的概率分布描述使用条件。两种口径均保留。 |
| s02-A35 | 387 | [Breiman 与 Cutler 的随机森林说明](https://www.stat.berkeley.edu/~breiman/RandomForests/cc_home.htm)在 Unsupervised learning 节说明如何扩展到无标记数据。保留无监督聚类用法，避免将随机森林整体列为无监督算法。 |
| s03-08 | 389 | [Rodney Brooks 的回顾](https://rodneybrooks.com/the-origin-of-robot-arm-programming-languages/1000/)将后来称为 PUMA 的机械臂转让给 Unimation 的时间定为 1978 年。[Hokuyo 工业机器人史](https://hokuyo-usa.com/application/files/4417/2667/9375/Hokuyo_2024_-_Whitepaper_-_History_of_Robotics_in_Industrial_Automation_-_Final_2.pdf)物理页 6–7 区分早期 Unimate 和 1978 年推出的 PUMA。按型号修正年代。 |
| s06-D11 | 406 | [牛津大学 Strachey 纪念展目录](https://www.cs.ox.ac.uk/strachey100/Strachey_booklet_slim.pdf)物理页 7 第 8 项列出作者、1959 年论文题名及分时、多道程序设计主题。月份与教材不一致，只记年份。作者自述不足以支持“首次提出虚拟化”。 |
| s06-D12 | 406 | [Springer 论文参考文献](https://link.springer.com/chapter/10.1007/978-3-642-30359-3_10)与[白皮书书目](https://scirp.org/reference/referencespapers?referenceid=418650)一致列出 Software & Information Industry Association、题名及 2001 年。机构简写按 SIIA，书目不能证明首次使用该术语的月份。 |
| s06-D14 | 407 | [金蝶国际 2008 年度业绩公告](https://investor.kingdee.com/static//notice/en/ltn20090325296.pdf)物理页 18 明列 Kingdee 旗下友商网与 IBM 的 SaaS 合作，厂商名“金碟”改为“金蝶”。 |
| ch14b-29 | 502 | [Fielding 博士论文第 5.1.5 节](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm#sec_5_1_5)将 hypermedia as the engine of application state 列为统一接口约束。按完整术语恢复，去掉“后发式／启发式”的歧义。 |
| ch15a-14 | 520 | [美国国会图书馆 SGML 格式说明](https://www.loc.gov/preservation/digital/formats/fdd/fdd000465.shtml)的 History 段和标准编号区分 20 世纪 60 年代 IBM 的 GML 与 1986 年的 ISO 8879，避免将前身年代直接用于 SGML。 |
| ch16a-17 | 551 | [同期技术文章](https://www.ardent-tool.com/memory/pdf/sdramart.pdf)物理页 2 比较 BEDO 与 SDRAM 厂商支持情况，[RAM Guide](https://www.tomshardware.com/reviews/ram-guide,89-7.html)说明芯片组选择。两者均属 DRAM，正文只写厂商选择，不推断全面替代的时间。 |
| ch18c-88 | 674 | [NIST 收录的 1998 年会议论文](https://csrc.nist.gov/files/pubs/conference/1998/10/08/proceedings-of-the-21st-nissc-1998/final/docs/paperf9.pdf)首页列出 Wenliang Du、Aditya P. Mathur 及 Purdue University。物理页 7 的图 1 与本节生命周期表述相符，按论文发表时署名修正单位。 |

## 正文及表 15-1


| 编号 | PDF 物理页 | 处置依据 |
|---|---:|---|
| `s03-07` | 393 | 前后成对描述主动与从动机械手，保留两者的动作对应关系。 |
| `r2-s03-01` | 391 | 本段接着讨论从环境获取并收集这些信息。“具有”后接动作时缺少能力类中心语，用“能够记录”接通原意。 |
| `s04-02` | 394 | 底本从两家机构写到句末，删去未闭合的判断句结构，保留底本列出的关系。 |
| `s05-D04` | 400 | 句首已有被定义对象，四项组成完整列出，移除句尾孤立的“数”。 |
| `s05-D08` | 401 | 同句“用信息换能量”支持减少能耗的含义，正文采用非极值表述。 |
| `s06-D16` | 407 | 同段定义已列出“捕获、管理和处理”，首项沿用该段的“捕获”。 |
| `s06-D19` | 409 | 相邻完整句已陈述用户无法理解分析结果这一问题，移除重复残句。 |
| `s02-30` | 418 | 同句明确写出客户端发出请求、服务器按请求回送数据，采用与该例一致的两端称谓。 |
| `s04-16` | 476 | 本段明确可单独跟踪各层，随后举例说明持久化框架封装数据访问。拆句表达已经给出的关系。 |
| `r2-mvc-01` | 460 | 同页视图说明及图 13-2 显示视图可直接查询模型并接收更新。保留此条关于界面扩展的结论，去掉与同节示例矛盾的全称断言。 |
| `ch15a-25` | 522 | 同页表前引导句明确说明表 15-1 概述国内 SOA 实施现状，两列行业、构建与集成条目与之相符。 |
| `ch15a-58` | 528 | 紧邻的英文全称明确写作 Business Process Management；保留后面的业务指标监控说明。 |
| `ch15b-18` | 531 | 同句列举多种可用格式，并明确统一格式是按开发需求作出的选择。 |
| `ch15b-19` | 531 | 本句开头已明确资源状态保存在服务端，“保证在服务端”是紧邻重复成分。 |
| `ch15b-41` | 534 | 本句是无状态、接口粒度等列表的引导语，删除并列残片。 |
| `ch16b-063` | 589 | 本项标题明确支持追踪和反向追踪，下一项也说明定位、修复错误的用途。 |
| `ch19c-040` | 703 | 物理 703 页明确将索引字段写作 stday（统计日期），紧邻的等于当天条件也使用 stday。正文保留已整理的日期条件，避免复制造成歧义的变体。 |

表 15-1 的题名作为清洗稿题名同步到 Markdown、SVG 和图表登记。独立复核确认两列、左侧三项和右侧五项及其顺序对应底本，渲染无截断或重叠。

## 项目名称

教材物理页 503（印刷页 496）的故障注入工具写作 Chaosblade。[项目英文 README](https://github.com/chaosblade-io/chaosblade/blob/master/README.md) 标题采用相同拼写（2026-12-21 核对），保留底本写法。该依据只确认名称拼写，不用于判断开源年份。
