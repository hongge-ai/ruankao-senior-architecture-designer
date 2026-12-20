# 来源与待核事项

## 教材与大纲

- [大纲页码映射](../sources/00-系统架构设计师考试大纲/README.md#大纲页码映射) · [教材扫描覆盖范围](./源文件身份核查-教材PDF为OCR重建文本.md)
- [教材 OCR 未决清单](./教材OCR未决清单.md) · [图表辨认限制](#图表辨认限制)
- [词句与公式修订依据](./教材OCR修订依据.md) · [勘误及依据](../catalog/errata.json) · [图表、页码与来源](../catalog/figures.json)

## 真题逐年清洗记录

[待补题图](./待重画图表清单.md) · [争议答案](./真题图表与答案依据.md#争议答案) · [题图底本](./真题图表与答案依据.md#图表)

各年保留首选题号与原始版本的对应关系、题源差异和教材位置。

[2016](./2016年真题编排与核查记录.md) · [2017](./2017年真题编排与核查记录.md) · [2018](./2018年真题编排与核查记录.md) · [2019](./2019年真题编排与核查记录.md) · [2020](./2020年真题编排与核查记录.md) · [2021](./2021年真题编排与核查记录.md) · [2022](./2022年真题编排与核查记录.md) · [2023](./2023年真题编排与核查记录.md) · [2024](./2024年真题编排与核查记录.md) · [2025](./2025年真题编排与核查记录.md) · [2026 年来源与缺口](./2026年真题来源核查.md)

## 学习手册核查

[考频样本与逐题归类](./核心考点精要-考频样本.md) · [大纲和教材覆盖映射](./核心考点精要-覆盖复核.md)

## 图表辨认限制


| 图表 | PDF 物理页／印刷页 | 回查位置与结论 |
|---|---:|---|
| [图 1-7](../assets/figures/textbook/ch01-introduction/figure-01-07.svg) | 23／14 | Clean 年代的十位被箭头压盖。模块化编程至构件技术的重叠线型仍有歧义，保留 19?0s 与单一虚线。 |
| [表 2-4](../assets/figures/textbook/ch02-computer-system-fundamentals/figure-t02-04.svg) | 62／53 | C 级数量沿用此前有据勘正，与 PDF 可见写法不同。 |
| [图 3-14](../assets/figures/textbook/ch03-information-system-fundamentals/figure-03-14.svg) | 139／130 | 「咨询」端没有可确认的箭头。 |
| [图 4-5](../assets/figures/textbook/ch04-information-security-fundamentals/figure-04-05.svg) | 165／156 | 第三条消息沿用此前有据勘正，由 A 指向 B。 |
| [图 4-11](../assets/figures/textbook/ch04-information-security-fundamentals/figure-04-11.svg) | 181／172 | PDF 顶部作「业务数据」，SVG 沿用按同节正文校正的「业务战略」。 |
| [图 5-3](../assets/figures/textbook/ch05-software-engineering-fundamentals/figure-05-03.svg) | 187／178 | 精确交点在淡色辅助线交叠处不可辨。 |
| [图 5-8](../assets/figures/textbook/ch05-software-engineering-fundamentals/figure-05-08.svg) | 224／215 | 右侧部分标签的原字形无法确认。 |
| [表 8-11](../assets/figures/textbook/ch08-quality-attributes-and-evaluation/figure-t08-11.svg) | 308／299 | 图表跨物理页 308–309／印刷页 299–300。场景 8、14 沿用此前按英文内容统一的译文，与表 8-12、8-13 一致。 |
| [图 12-14](../assets/figures/textbook/ch12-information-system-architecture/figure-12-14.svg) | 455／448 | 图右侧上下两个检查步骤之间的连线无法确认。 |
| [图 13-9](../assets/figures/textbook/ch13-layered-architecture/figure-13-09.svg) | 469／462 | 两处表头、图上方说明与图题的类名举例不一致，保留各处可辨字样。 |
| [图 15-8](../assets/figures/textbook/ch15-service-oriented-architecture/figure-15-08.svg) | 539／532 | 保留左侧三个可辨的「展示层」标签。 |
| [图 16-12](../assets/figures/textbook/ch16-embedded-system-architecture/figure-16-12.svg) | 564／557 | 子图 (a) 和 (b) 位于物理页 563–564／印刷页 556–557。原图轨迹和 LLF 算法说明在两个时间点不一致，保留原图轨迹。 |
| [图 16-14](../assets/figures/textbook/ch16-embedded-system-architecture/figure-16-14.svg) | 569／562 | 第三张重叠消息卡片只确认到 msg，序号留空。 |
| [图 17-20](../assets/figures/textbook/ch17-communication-system-architecture/figure-17-20.svg) | 633／626 | 右下刀片服务器组的两条入线已复核。接入设备遮挡处其余斜线的端点仍待核。 |
| [图 17-23](../assets/figures/textbook/ch17-communication-system-architecture/figure-17-23.svg) | 636／629 | 两侧 Vx10 上联与 Vx1 至 Vx5 的编号可辨，交叠处部分端口对应仍待核。 |
| [图 18-9](../assets/figures/textbook/ch18-security-architecture/figure-18-09.svg) | 652／645 | 便携设备的独立连线仍待核。 |
| [图 18-24](../assets/figures/textbook/ch18-security-architecture/figure-18-24.svg) | 679／672 | 局部叠线仍待核，SVG 沿用按可见端点复原的线段。 |
| [图 19-3](../assets/figures/textbook/ch19-big-data-architecture/figure-19-03.svg) | 684／677 | 三条输出线的标签无法判读，SVG 中保留空框。 |
| [图 19-15](../assets/figures/textbook/ch19-big-data-architecture/figure-19-15.svg) | 706／699 | 部分浅色框内字形不可辨，SVG 保留缺字标识。 |
| [图 19-16](../assets/figures/textbook/ch19-big-data-architecture/figure-19-16.svg) | 708／701 | 跨层上箭位于两库之间，箭头对应哪一库仍无法判定。 |
| [图 3-10](../assets/figures/textbook/ch03-information-system-fundamentals/figure-03-10.svg) | 132／123 | 物理页 132 的功能列标题在「生」后只有淡影，保留可辨的「生」。 |
| [图 3-16](../assets/figures/textbook/ch03-information-system-fundamentals/figure-03-16.svg) | 146／137 | 物理页 146 的中间计划框「级生产计划」前仅见残笔，空出该字位。 |
| [图 4-3](../assets/figures/textbook/ch04-information-security-fundamentals/figure-04-03.svg) | 163／154 | 物理页 163 扫描区第②条消息的 E 后下标无法辨清，SVG 留空。 |
| [图 4-4](../assets/figures/textbook/ch04-information-security-fundamentals/figure-04-04.svg) | 163／154 | 物理页 163 扫描区第②条消息首个 E 的下标可辨 K，后一个字位仍不确定。 |

图 1-7 的图面另有四处辨认极限，可回到物理页 23 的同一图面核对。ADL 分支下的 C2 小框内笔画不可辨。右下「软件版权」与相邻文字压盖，无法分清是否另有「保护」二字。1980 年份旁「入／人／λ」首字难辨。「软件生态系统 2003」接点有多线粘连，不能从交叠处逐条分离。
