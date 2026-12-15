# PoE2 知识库

[1.0 藏身处赚钱 · 12 月 13 日](docs/1.0-hideout-income.md)　交易所三合一、跨币种倒货、石板词缀、指挥官派遣。

## 1.0 终局怎么选 · 2026-12-11

**12 月 11 日更新。** 官方 1.0 预览树已发布。8 个普通施毒几率小点改为结算速度、时长或强度；黑僧可新增 20% 残片效能。攻击流血的旧几率点同样被替换，装备给 25% 仍是模拟假设。[新旧树逐项对照](docs/1.0-dec11-tree-changes.md)

**孢子＋瓦斯毒弓首选追猎，先按 8 层普通毒配装。** 每轮有两枚孢子炸中首领时，包含补瓦斯的 1.2 次攻击/秒已越过模型的维持门槛。下表保留 12 月 10 日毒爆箭与流血的对照；仪式师弩炮仍取决于装备施加率。[孢子满层条件](docs/1.0-toxic-growth-stack-speed.md) 这里只比较单目标输出，基准取零层凋零，后续不单列凋零档。开荒等升华选定后单独设计，可以换武器和技能。

| 终局候选 | 30 秒站桩 · 持续伤 / 总 DPS | 30 秒走位 · 持续伤 / 总 DPS | 影响选择的条件 |
|---|---:|---:|---|
| 仪式师 · Plasma Blast | 3874 / 7229 | 2425 / 4289 | 成功施加即恶化。追平黑僧毒爆箭总伤，站桩需约 17% 施加率，走位需约 24%。 |
| 黑僧 · 毒爆箭＋气云＋毒藤 | 2602 / 6155 | 1838 / 4170 | 紫焰放大命中和毒的底数。按即时残片辅助、效能天赋及 70% 拾火率计算。 |
| 追猎 · 同一套毒弓 | 1551 / 3179 | 1005 / 2091 | 双倍普通毒上限配合更短毒时长，气云与毒藤另算。酸性药剂刷新旧毒的规则仍影响上限。 |

表中两边武器平均合格伤害均为 300，装备给对应异常 25% 施加率，无预铺，走位按打 4 秒、停 2 秒。这个 25% 是模拟输入。若装备给 0%，30 秒站桩的黑僧、追猎毒爆箭仍有 6121、3119 总 DPS；仪式师弩只剩 3355 直伤。即使有 25%，弩在开场 8 秒也只来得及打两炮，有 56.25% 的概率一次流血都没挂上。[模拟与反超门槛](docs/1.0-ritualist-vs-poison-bow.md) · [残片配置与追猎药剂](docs/1.0-dec10-poison.md)

**两把旧矛各自验证了什么？**

- **神庙女王矛 Atziri’s Contempt** 用枪阵插满 30 枚，再用碎裂恶意打一次 7 倍爆炸来挂重流血。0.5 的 poe.ninja 有 592 人装备，98 人给引爆直连 Bleed III，其中 92 人是血法。1.0 仪式师能把元素伤计入流血，但旧辅助停产，引爆又有 50% less 异常强度，仍要找施加来源。[女王矛机制与角色样本](docs/1.0-atziris-contempt.md)
- **无限毒矛 Splinter of Lorrata** 的旧黑僧玩法靠密集命中叠毒、蓄满瘟疫使者，再用阿拉卡力的欲望打出爆发。1.0 已改动这套联动；目前看好黑僧毒弓的依据是紫焰能持续做大普通毒和云毒。[瘟疫使者旧版复盘](docs/pre-1.0-poison-and-bleed.md)

下一次重算最值得补三项数据：新版装备能给弩多少有效流血几率、药剂云的实际伤害系数、实战能否按模型频率完成蓄力和拾火。[1.0 官方蓝贴](https://pathofexile2.com/community/post/683) · [官方天赋树导出](https://github.com/grindinggear/poe2-skilltree-export/commits/main/)

## 专题文档

- [1.0 二次试炼转追猎毒弓](docs/1.0-pathfinder-poison-bow-campaign.md) · 接冰弩少量洗点版，含 45–50 点洗法、逐幕宝石与天赋图、物理＋混沌选弓速查。

- [1.0 锐眼冰弩剧情开荒](docs/1.0-deadeye-ice-crossbow-campaign.md) · 从河岸到第六幕的固定宝石、逐段天赋、换弩门槛与首领伤害。

- [初入异界的炸坟过渡](docs/1.0-expedition-starters.md) · 30 崇高口径下的追猎毒弓、灵吸巫妖、榴弹古灵和植物先知。

- [追猎孢子＋瓦斯的满毒攻速](docs/1.0-toxic-growth-stack-speed.md) · 6／8／10 层上限、实际重叠枚数与补瓦斯节奏。

- [烈焰爆破＋黏油弹烧地板](docs/1.0-flameblast-oil-grenade.md) · 十层点燃的品质乘区、续油清图和 30 崇高预算取舍。

- [开服前三天的廉价暗金构筑](docs/1.0-budget-uniques.md) · 旧赛季开服报价、第 3 天角色、关键机制与换装条件。

- [亚马逊喷油龙与连击得球](docs/1.0-amazon-oil-barrage.md) · 惡魔貓旧版来源及 1.0 强化引导限制。

- [1.0 武器大师升华全览](docs/1.0-master-at-arms.md) · 三路取点、七种武器专精、三种文化和三套战团技能。

- [欧罗追猎 · 斯瓦林和双剑交互天赋图](docs/1.0-oro-planner.html) · 91 级游侠出门，116 点分段路线、三点换装、装备珠宝、五辅助与两套 PoB 2 导入码。下载 HTML 后用浏览器打开。
- [追猎火闪剑 · 游侠起点](docs/1.0-svalinn-ranger.md) · 120 点斯瓦林华服，稳妥与刷图两版共用前 114 点，规避战士起点故障。
- [追猎火闪剑 · 斯瓦林华服（战士起点）](docs/1.0-svalinn-ir.md) · 霸体转甲，124 点天赋图、游戏规划器文件、PoB 导入码与镶嵌清单。
- [1.0 直击构筑调研](docs/1.0-hit-builds.md) · 对照弓、弩、法术和近战的命中段、实际循环与旧角色样本。
- [攻击命中施加流血的来源与代价](docs/1.0-attack-bleed-chance.md) · 核对弩炮、女王矛与装备机会成本。
- [神庙女王矛与流血](docs/1.0-atziris-contempt.md) · 血岩长枪叠层、碎裂恶意引爆和仪式师所需的施加来源。
- [仪式师已恶化流血 vs. 毒弓](docs/1.0-ritualist-vs-poison-bow.md) · 对照单层秒伤、实战窗口均值和追平黑僧所需的施加率。
- [1.0 流血恶化来源](docs/1.0-bleed-aggravation.md) · 按施加、命中、控制和野猪灵核对装备、辅助与待确认的天赋。
- [1.0 旧升华玩法改动](docs/1.0-returning-ascendancies.md) · 核对狱炎师、仪式师、祈求者等旧升华的资源循环、触发类型与异常来源。
- [12 月 10 日 PN 与黑僧毒弓](docs/1.0-dec10-poison.md) · 核对残片辅助、天赋、酸性药剂和穿刺伤口，重算追猎与黑僧的单目标 DPS。
- [1.0 前的毒与流血构筑](docs/pre-1.0-poison-and-bleed.md) · 以 0.5.5h 为基准，记录异常公式、装备词缀、辅助宝石和代表性构筑。
- [1.0 血法流血终局候选](docs/1.0-blood-mage-bleed.md) · 复盘旧元素流血，评估物理法术、长矛和剑系在新版的构筑空间。
- [1.0 终局毒系候选](docs/1.0-poison-pathfinder.md) · 对照追猎毒弓、双匕首与刺客重毒，区分普通毒、气云坏死毒和毒藤伤害。
- [1.0 单目标 DPS 模拟](docs/1.0-dot-dps.md) · 对照 0%、10%、25%、50% 装备施加率，含短战、长战和伤害分项。

## 1.0 天赋树核对 · 2026-12-08

GGG 已公布天赋改动摘要和部分升华图，蓝贴称完整天赋树数据与 JSON 将在上线前不久提供。本次核对时，官方 PoE2 导出仓库主线最新提交为 **0.5.5**，PoB 的开发分支树目录最高为 **0_5**，PoE2DB 主树规划器默认加载 **0.5**。核对完整树优先看官方导出仓库的提交记录，版本标签可能落后于主线。[GGG 蓝贴](https://pathofexile2.com/community/post/683) · [官方导出提交记录](https://github.com/grindinggear/poe2-skilltree-export/commits/main/) · [PoB 树数据](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/tree/dev/src/TreeData) · [PoE2DB 规划器](https://poe2db.tw/us/passive-skill-tree/)

- **追猎与刺客。** 毒系候选已计入天赋树移除施毒来源及已公布的升华效果。追猎四层示例只使用技能、辅助和升华。新树在暗影／武僧区增加 166 个暗影主题天赋，在女猎手／游侠区增加 31 个女猎手主题天赋和 35 个药剂天赋。两边达到同一层数、攻速和生存目标各要多少点，仍待完整连线核算。[刺客升华原图](https://web.poecdn.com/public/news/2026-12-08/Assassin_Tree_Part1.png) · [毒系候选](docs/1.0-poison-pathfinder.md)
- **血法与共同成本。** 女巫／女术士区新增 23 个物理法术与钉身主题天赋，同时全树移除了几乎所有提高暴击率的来源。血法的基础法术暴击率、最终暴击率与物理大流血覆盖要分别计算。全树 63 个珠宝孔移出属性主干，旧角色的珠宝数量和过路成本需要重算。当前排序只表示优先验证顺序。[GGG 天赋改动](https://pathofexile2.com/community/post/683) · [血法流血候选](docs/1.0-blood-mage-bleed.md)

## 公开资料入口

| 资料 | 用途 |
| --- | --- |
| [GGG 0.5.5 补丁](https://www.pathofexile.com/forum/view-thread/4000864)、[0.5.5h 赛季结束公告](https://www.pathofexile.com/forum/view-thread/4023015)、[1.0.0 蓝贴](https://pathofexile2.com/community/post/683) | 确定版本边界和数值改动。查历史规则时，可以从新补丁的旧值回溯。 |
| [PoE2DB](https://poe2db.tw/us/) · [中毒](https://poe2db.tw/cn/Poison) / [流血](https://poe2db.tw/cn/Bleeding) | 查游戏说明、技能分段、辅助宝石、装备底材、词缀和升华。页面随客户端更新，引用历史数值时要和补丁或带版本的资料交叉核对。 |
| [Path of Exile 2 Wiki](https://www.poe2wiki.net/) | 社区百科入口，可用于补充术语和机制。本次访问遇到站点验证，正文的数值引用使用了另外可核对的来源。 |
| [Maxroll 构筑库](https://maxroll.gg/poe2/build-guides) | 查开荒到终局的装备、连法和实战循环。正文使用标注 **The Forbidden Rites / 0.5.5** 的攻略。 |
| [Path of Building Community](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2) | 复算单层异常、叠层覆盖和目标减益。正文锁定 [1.0 蓝贴发布前的代码提交](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/commit/85a2b8dbe5b4)，用于检视计算模型。 |
| [poe.ninja 构筑榜](https://poe.ninja/poe2/builds) | 查对应赛季和时间点的角色样本，观察装备和辅助宝石搭配。榜单使用率只反映可见样本，不能直接换算成伤害收益。 |
