# PoE2 知识库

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
