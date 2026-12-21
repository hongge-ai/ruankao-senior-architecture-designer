# 教材现行 OCR 修订依据

以下列出词句、公式或图表可据入库教材定位的修订。仍需核对的问题见[教材 OCR 未决清单](./教材OCR未决清单.md)。

## 术语、版本、史实与图表

下表页码指入库教材物理页。外部文献按各自标注的页码或章节定位，核对日期为 2026-12-21。

| 编号 | PDF 物理页 | 处置依据 |
|---|---:|---|
| ch1a-019 | 14 | [北约两次软件工程会议报告](http://homepages.cs.ncl.ac.uk/brian.randell/NATO/)中，1968 年《Software Engineering》电子版第 22 页把软件设计者比作建筑师，正文和索引未检出 software architecture。1969 年罗马会议《Software Engineering Techniques》（1970 年 4 月出版）电子版第 9 页有 Sharp 使用这一术语及以 OS/360 为例的发言，第 124 页列姓名缩写。按可定位的用例修订，不推断全球首次使用时间。 |
| ch1a-025 | 15 | Kruchten、Obbink、Stafford 的 [IEEE Software 历史综述授权俄译本](https://osp.ru/os/2006/03/1156577)在 1991 年条目中点明 Winston 与 Walker Royce 父子，文献 9 列出 TRW Quest 第 14 卷第 1 期的文章。[Kogut 与 Clements](https://www.sei.cmu.edu/documents/232/1994_019_001_30085.pdf)第 4 页文献 10 也列出两位 Royce、题名和 1991 年。按两者恢复人名与论题，未将连接开发过程和技术的观点改述为首次定义。 |
| ch1a-038 | 18 | [首届 WICSA 论文集](https://link.springer.com/book/10.1007/978-0-387-35563-4)标明 1999 年 2 月。[IFIP 公报第 36 期](https://www.ifip.org/images/stories/ifip/public/Archive/Bulletins/bullno36.pdf)物理页 39 将软件架构工作组列为 WG 2.10，成立于 2000 年。[IEEE Software 历史综述](https://osp.ru/os/2006/03/1156577)的 1999–2005 年段依次提到首次会议、工作组、Worldwide Institute of Software Architects 和 Open Group 的 ADML，与教材顺序相符，另在组织介绍中明列缩写 WWISA。工作组年份按 IFIP 公报，协会年份仍待核。 |
| ch2b-031 | 64 | SEI [软件 CMM 1.1 技术报告](https://www.sei.cmu.edu/documents/1093/1993_005_001_16214.pdf)封面及物理页 10 说明 1.1 版报告日期与 1.0 版发布时间，排除 1994 年才共同开发的说法。[CMMI 报告](https://www.sei.cmu.edu/documents/669/2001_005_001_13913.pdf)前言第 v 页区分国防部、NDIA 系统工程委员会的支持与各方联合开发，限于 CMMI 项目。 |
| ch5a-039 | 194 | [Paulk 的软件 CMM 论文](https://www.se.rit.edu/~swen-256/resources/cmm-small.pdf)物理页 3 明列 1.1 版的 18 个关键过程域、52 个目标和 316 项关键实践。前两项与本段一致，“3168种关键时间”按第三项恢复，数据不适用于后文的 CMMI。 |
| ch5c-034 | 219 | [Prowell、Trammell、Linger、Poore《Cleanroom Software Engineering: Technology and Process》](https://www.informit.com/store/cleanroom-software-engineering-technology-and-process-9780201854800)（1999）Introduction 中 IBM 海量存储控制单元适配器一段，产品、销量及退役时间吻合。未收到的现场故障报告限于用净室方法开发的微码，不能扩大到整台设备或断言没有故障。 |
| ch6a-055 | 233 | [Childs 1968 年论文](https://archive.org/stream/DTIC_AD0677053/DTIC_AD0677053_djvu.txt)第 X 节 Examples，印刷页 31–32，说明在 IBM 7090 上运行两个例子。只恢复实例运行环境，不推定完整系统的实现范围。 |
| ch8b-066 | 291 | Paul C. Clements 的 [CMU/SEI-96-TR-008](https://www.sei.cmu.edu/documents/1148/1996_005_001_16469.pdf)封面注明 1996 年 1 月。印刷页 1、17 说明预测期为此后 5～10 年，目录 3.1–3.5 列出五个方向，印刷页 11 的 3.3 为架构评估与分析。补全姓名和预测基准，避免误读为从教材出版年起算。 |
| ch8c-101 | 298 | Kazman、Klein、Clements 的 [CMU/SEI-2000-TR-004](https://www.sei.cmu.edu/documents/629/2000_005_001_13706.pdf)第 8.3 节印刷页 27 将可用时间与已记录的架构信息、系统风险并列，用于决定第 3 步介绍架构的详细程度。后列技术约束、外部系统、架构方法三项与教材相符。“时间可用性”指可用于介绍的时间，不是系统可用性。 |
| ch9r2a-020 | 314 | 欧盟委员会 [CORDIS 第 1515 号项目](https://cordis.europa.eu/project/id/1515)标题给出 Software Production and Maintenance Management Support 及缩写 SPMMS，项目期为 1984-10-01 至 1989-04-01，隶属第一期 ESPRIT。项目目标是支持软件生命周期的管理活动，按此确定中文释义与隶属关系。 |
| ch9r2a-022 | 318 | [ESA PSS-01-21 第 2 版](https://ecss.nl/wp-content/uploads/2019/04/ESA-PSS-01-21_Issue2(April1991).pdf)（1991 年 4 月）附录 A 印刷页 22 的 OPERATIONAL PROFILE 条目以时间分布或可能输入范围内的概率分布描述使用条件。两种口径均保留。 |
| s01-A17、s01-A18 | 382 | 中国信息物理系统发展论坛《信息物理系统白皮书（2017）》第 4.2.4 节印刷页 53、56。前者明确购买者是企业用户，成为生产工具的是工业产品。后者确写“单调角色”，不改为“单一角色”。 |
| s02-A35 | 387 | [Breiman 与 Cutler 的随机森林说明](https://www.stat.berkeley.edu/~breiman/RandomForests/cc_home.htm)在 Unsupervised learning 节说明如何扩展到无标记数据。保留无监督聚类用法，避免将随机森林整体列为无监督算法。 |
| s03-08 | 389 | [Rodney Brooks 的回顾](https://rodneybrooks.com/the-origin-of-robot-arm-programming-languages/1000/)将后来称为 PUMA 的机械臂转让给 Unimation 的时间定为 1978 年。[Hokuyo 工业机器人史](https://hokuyo-usa.com/application/files/4417/2667/9375/Hokuyo_2024_-_Whitepaper_-_History_of_Robotics_in_Industrial_Automation_-_Final_2.pdf)物理页 6–7 区分早期 Unimate 和 1978 年推出的 PUMA。按型号修正年代。 |
| s05-D05 | 400 | 世界经济论坛与中国信通院的 [Digital Twin Cities: Framework and Global Practices](https://www.caict.ac.cn/english/research/rs/202205/P020220510494346383935.pdf)印刷页 8 的 2017 年定义列出 resilience、sustainability、liveability，页 50 注 5 指向 [Mohammadi 与 Taylor 的论文](https://doi.org/10.1109/SSCI.2017.8285439)。[清华大学出版社《数字孪生概述》样章](https://www.tup.tsinghua.edu.cn/upload/books/yz/097964-01.pdf)印刷页 2–3 同段译作“韧性”。据此校正“弹复性”，并列三项城市属性。 |
| s06-D11 | 406 | [牛津大学 Strachey 纪念展目录](https://www.cs.ox.ac.uk/strachey100/Strachey_booklet_slim.pdf)物理页 7 第 8 项列出作者、1959 年论文题名及分时、多道程序设计主题。月份与教材不一致，只记年份。作者自述不足以支持“首次提出虚拟化”。 |
| s06-D12 | 406 | [Springer 论文参考文献](https://link.springer.com/chapter/10.1007/978-3-642-30359-3_10)与[白皮书书目](https://scirp.org/reference/referencespapers?referenceid=418650)一致列出 Software & Information Industry Association、题名及 2001 年。机构简写按 SIIA，书目不能证明首次使用该术语的月份。 |
| s06-D14 | 407 | [金蝶国际 2008 年度业绩公告](https://investor.kingdee.com/static//notice/en/ltn20090325296.pdf)物理页 18 明列 Kingdee 旗下友商网与 IBM 的 SaaS 合作，厂商名“金碟”改为“金蝶”。 |
| ch12-open-04 | 412 | 香农 [A Mathematical Theory of Communication](https://people.math.harvard.edu/~ctm/home/text/others/shannon/entropy/entropy.pdf)（1948，勘正重印本）第 6 节第 11–12 页用熵度量不确定性，指出独立时条件熵不变。第 12 节第 20–21 页给出的传输率为信源的熵率减去已知接收信号时信源的条件熵率。原文支持平均减少的量，未据此认定教材中文句子为逐字译文，改用转述。 |
| s03-D039 | 444 | [希赛的规划方法解析](https://www.educity.cn/tiku/352043.html)在 BIAIT 和 ROI 之间列出“产出/方法分析（E/MA）”。[Steffensen（1991）](https://archive.org/stream/DTIC_ADA246527/DTIC_ADA246527_djvu.txt)第 VI 章 I 节印刷页 77–78 以 ends 指组织过程的产出，以 means 指实现这些产出所需的输入和过程。保留教材译名并补全英文。 |
| s03-D028 | 444 | 同一论文第 VII 章 A 节印刷页 92 明列 Chargeout。[Wetherbe 的出版目录](https://www.depts.ttu.edu/rawlsbusiness/people/faculty/isqs/james-wetherbe/documents/jim_wetherbe_cv.pdf)物理页 15 也列出其与 Dickson 在 1979 年合著的 Zero-Based Budgeting: An Alternative to Chargeout Systems。仅订正 chargout 的拼写，其余两项名称仍待核。 |
| s04-D53 | 448 | [Mauro Regio 案例中文译文](https://www.yeec.com/thread-11675-1-1.html)导言以方括号标注 HL7WSP，文末书目对应 HL7 Web Services Profile。该标记并非 Basic Profile 的首字母缩写。按 [IHE 附录 V.3.1.1](https://profiles.ihe.net/ITI/TF/Volume2/ch-V.html)保留规范名称，不另造缩写。 |
| s04-D43 | 450 | [HL7 V3 消息开发框架 3.3 版](https://www.hl7.org/documentcenter/public/standards/V3/mdf99.pdf)印刷页 2-8 的 Storyboard 词条为交互或用例序列，与下句的消息交换顺序对应，“级数”据此订正。 |
| s04-D45 | 452 | [同一案例中文译文](https://www.yeec.com/thread-11675-1-1.html)分别描述不确认、立即确认等消息模式。HIS 与 LIS 实例第 3 项明示立即确认，保留发送负载和返回确认的时序。 |
| s04-D47 | 455 | [《以服务为中心的企业整合》](https://www.cnblogs.com/tjuiems/archive/2008/09/25/1299005.html)在 Ramp Coordination 活动第 5 项和服务第 6 项都写明检查关门。保留该案例的服务名称和用途，不据此翻译一般航空术语。 |
| s07-D21、s07-D22、s07-D23 | 485 | [张逸《PetShop 的系统架构设计》图五](https://www.cnblogs.com/wayfarer/archive/2006/04/14/375382.html)的[英文图](https://www.cnblogs.com/images/cnblogs_com/wayfarer/change/ps05.gif)在 Profile 下列出 Shopping Cart、Wish List、User’s Profile。右邻 Profile DAL 的模块是 Inventory and Orders Data Access，和下方订单库、库存库互证，订正第二个重复标题。 |
| ch14b-29 | 502 | [Fielding 博士论文第 5.1.5 节](https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm#sec_5_1_5)将 hypermedia as the engine of application state 列为统一接口约束。按完整术语恢复，去掉“后发式／启发式”的歧义。 |
| ch14c-66 | 509 | [同程旅行技术访谈](https://www.infoq.cn/article/4hvcpzwmbgsubyongzju)的[平台原图](https://static001.geekbang.org/infoq/41/416d75234b529ee9385cb21859a0663c.png)及本节 Ceph 远端、本地存储的对举，支持把存储格 Local/Route 改为 Local/Remote。网络格仍是 Calico/Linux Route。平台专名和 Wangler 拼写相同。CI/CD 恢复斜线，DevOps 后两行与原图有异，保留教材清楚列出的两个资源管理项。 |
| ch14c-67 | 512 | [申通核心系统上云案例](https://developer.aliyun.com/article/765558)首幅混合态架构图明确左右外部域名为 sto-express.cn 和 sto.cn，两个内部域名均为 stosystem.com。按同格修正后缀与右栏“阿里云 DNS”，只核对历史图中文字。 |
| ch14c-69、ch14c-70、ch14c-71 | 516 | [特步全渠道中台案例](https://developer.aliyun.com/article/771012)第一幅架构图对应十二个前台渠道、七组运营功能、九个服务中心和四个后台系统。按同格恢复三处“商城”、销售结算管理、调拨管理、库位管理、智能配补调、盘点服务、推送服务、两处 O2O 和 HR/OA。未加入案例图特有的分期标记。 |
| ch14c-72、ch14c-73 | 517 | 同一[特步案例](https://developer.aliyun.com/article/771012)第二幅架构图确认中心右下格是省略号。图中后台确列 CRM、库存平衡、全渠道运营平台。随文举例另列 SAP、生产系统和 HR/OA，不能将示例移入图中。 |
| ch15a-14 | 520 | [美国国会图书馆 SGML 格式说明](https://www.loc.gov/preservation/digital/formats/fdd/fdd000465.shtml)的 History 段和标准编号区分 20 世纪 60 年代 IBM 的 GML 与 1986 年的 ISO 8879，避免将前身年代直接用于 SGML。 |
| ch16a-17 | 551 | [同期技术文章](https://www.ardent-tool.com/memory/pdf/sdramart.pdf)物理页 2 比较 BEDO 与 SDRAM 厂商支持情况，[RAM Guide](https://www.tomshardware.com/reviews/ram-guide,89-7.html)说明芯片组选择。两者均属 DRAM，正文只写厂商选择，不推断全面替代的时间。 |
| ch16b-028 | 570 | [西门子对 James F. Ready 的回顾](https://blogs.sw.siemens.com/embedded-software/2018/01/04/james-f-ready-rip/)确认 Hunter & Ready 开发 VRTX。[21ic 史话](https://www.21ic.com/news/ce/254388.htm)与[阿里云书摘](https://developer.aliyun.com/article/83263)记载公司更名 Ready Systems、1981 年发布 VRTX 1.0、1987 年发布 VRTX32。结合表中 VRTX/OS 修正厂商名与 VRTS，末尾版本号仍待核。 |
| ch16b-029 | 571 | [开放手机联盟成立公告](https://www.openhandsetalliance.com/press_110507.html)记载 2007 年 11 月 5 日共 34 家企业（含 Google），订正“Google 与 84 家”。[MobileSyrup](https://mobilesyrup.com/2014/02/12/idc-says-android-had-78-1-of-the-q4-market-share/)、[品玩](https://www.pingwest.com/a/27241)和 [TechNews](https://cdn.technews.tw/2014/02/13/idc-android-2013-q4-market-share-near-80-percent/)报道的 IDC 数据均为 2013 年第四季度全球智能手机出货量中 Android 占 78.1%。用这一可核实的历史口径限定数字，不作全年份额或保有量解读。教材未注明统计出处，无法确认作者引用的是同一份报告。 |
| ch16c-35 | 593 | [《面向模式的软件架构》第 4 卷目录](https://www.gbv.de/dms/ilmenau/toc/679683275.PDF)第 12 章 Interface Partitioning 并列 Explicit Interface（281 页）和 Proxy（290 页）。据同一分类及对应模式，将“显示接口”订正为“显式接口”。 |
| ch17b-048 | 622 | [IAB 2016 年声明](https://www.iab.org/2016/11/07/iab-statement-on-ipv6/)同时提到双栈和纯 IPv6 部署增加。[《人民日报海外版》2022 年 8 月 29 日第 1 版](https://paper.people.com.cn/rmrbhwb/html/2022-08/29/content_25936591.htm)报道截至当年 7 月我国 IPv6 活跃用户 6.97 亿，固定、移动网络 IPv6 流量占比分别为 10%、40%。同期数据不支持笼统断言国内外均未规模部署。正文只保留既有投资、应用兼容与协议共存的因果关系，不把国内数据外推至全球。 |
| ch17c-82 | 639 | [3GPP TR 22.891 V14.2.0](https://www.3gpp.org/ftp/Specs/archive/22_series/22.891/)（2016 年 9 月，档案 `22891-e20.zip`）表 5.1-1 的 Smart grid system with distributed sensors and management 行与教材的能源分配、突发事件及电网重配置描述对应。One trip time latency 指事件触发消息的单向时延，小于 8 ms。断路器跳闸见上一个变电站保护与控制示例，不能移入本行，也不能将该示例推广为所有 5G 业务的时延要求。 |
| ch18c-88 | 674 | [NIST 收录的 1998 年会议论文](https://csrc.nist.gov/files/pubs/conference/1998/10/08/proceedings-of-the-21st-nissc-1998/final/docs/paperf9.pdf)首页列出 Wenliang Du、Aditya P. Mathur 及 Purdue University。物理页 7 的图 1 与本节生命周期表述相符，按论文发表时署名修正单位。 |
| ch19a-11 | 684 | [Matyashovskyy 的 Hadoop 管道示例](https://dzone.com/articles/lambda-architecture-with-apache-spark)与本页技术列表、Kafka 输入和 Redshift 输出相符。[原图](https://dz2cdn1.dzone.com/storage/temp/3361695-modern-pipeline.png)三个文件图标左上角都标 CSV。只恢复文件格式，不引入教材未画出的产品标志。 |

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
