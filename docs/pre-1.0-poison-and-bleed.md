# PoE2 1.0 前的毒与流血构筑

版本基准为 **0.5.5h**，即 Forbidden Rites 赛季结束时的抢先体验版本。宝石、升华和词缀保留英文名，便于查数据库和交易。 [0.5.5 补丁](https://www.pathofexile.com/forum/view-thread/4000864) · [0.5.5h 补丁](https://www.pathofexile.com/forum/view-thread/4016665) · [1.0 版本边界](https://pathofexile2.com/community/post/683)

## 算清单层，再算覆盖

| | 中毒 Poison | 流血 Bleeding |
| --- | --- | --- |
| 基础每秒伤害 | 减免前**物理与混沌**命中伤害之和 × **20%**，造成混沌持续伤害 | 减免前**物理**命中伤害 × **15%**，造成物理持续伤害 |
| 默认持续时间 | **2 秒**，个别技能另有基准 | **5 秒** |
| 生效实例 | 默认同时生效 **1 层**，扩容后取有效的最强几层 | 默认取最强的 **1 层**。目标移动或该层已被恶化（Aggravated）时为 **2 倍**，两者共用同一个倍率 |
| 施加 | 需要中毒几率或技能自带的施加方式 | 需要流血几率或技能自带的施加方式 |

两种异常均绕过能量护盾。毒爆箭的毒爆和毒气箭的毒云有各自的「视同命中」施加段，计算前先选对技能分段。已有流血的恶化状态随该层持续，新流血独立判断是否恶化。 [中毒说明](https://poe2db.tw/cn/Poison) · [流血与恶化说明](https://poe2db.tw/cn/Bleeding) · [毒爆箭](https://poe2db.tw/us/Poisonburst_Arrow) · [毒气箭](https://poe2db.tw/us/Gas_Arrow) · [PoB 异常与叠层代码](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/Modules/CalcOffence.lua#L5200)

```text
单层有效 DPS = 合格伤害类型的减免前单次伤害 × 基础系数
             × 异常强度 × 伤害生效速率 × 目标承伤修正 × 流血移动或恶化倍率
```

1. **单次伤害。** 武器底材、本地物理百分比与物理点伤先做大武器伤害，再算适用的附加点伤、技能倍率、攻击或武器类增伤、`more` 和暴击。命中暴击会放大那次异常的底数。同一阶段适用的 `increased/reduced` 加减，独立的 `more/less` 相乘。物理打出的毒仍吃生成阶段的物理伤害，常规混沌伤害词缀只会放大命中里符合条件的混沌部分。通用玩家增伤不会在异常生成后重复结算。 [伤害词缀说明](https://maxroll.gg/poe2/getting-started/damage-scaling) · [PoB 命中底数](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/Modules/CalcOffence.lua#L4250)
2. **异常强度和速率。** `increased Magnitude of Poison/Bleeding` 与适用的通用异常强度加总，`more Magnitude` 再乘。`deal damage faster` 提高每秒伤害并缩短持续时间。单纯增加持续时间提高单层总量和覆盖，单层每秒数值保持原值。 [异常强度](https://poe2db.tw/us/Magnitude) · [PoB 异常持续与 DPS](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/Modules/CalcOffence.lua#L5236)
3. **目标承伤。** 毒计算混沌抗性，`Despair` 降混沌抗；旧版 `Withered` 每层使目标受到的混沌伤害提高 **5%**，最多 **10 层**。它和适用的感电同属目标 `increased damage taken` 加区，与抗性修正相乘。流血受适用的通用承伤或物理持续伤害承伤影响。普通破甲、完全破甲的命中承伤词条、旧版 `Vulnerability` 和穿透均只按其命中条件结算。 [Withered](https://poe2db.tw/us/Withered) · [Despair](https://poe2db.tw/us/Despair) · [Vulnerability](https://poe2db.tw/us/Vulnerability) · [完全破甲](https://poe2db.tw/us/Fully_Broken_Armour)
4. **覆盖。** 稳定攻击时，活跃毒层可粗估为 `min(有效上限, 每秒有效施加次数 × 有效时长)`。施加次数要折算命中率、中毒率、实际命中目标的弹体数和输出空档。流血要看强暴击流血及恶化窗口，攻速的主要收益是更快刷出强层并维持覆盖。 [PoB 叠层与伤害估算](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/Modules/CalcOffence.lua#L5254)

例如，合格底数为 1,000 的一层毒，带 50% `increased Magnitude`，打在 20% 混沌抗、已有 5 层 Withered 和 20% 感电的目标上，每秒为 `1000 × 0.20 × 1.50 × 0.80 × (1 + 0.25 + 0.20) = 348`。同样底数的物理流血在无其他修正时为 **150 DPS**，恶化后为 **300 DPS**。

## 毒弓 · Pathfinder / Acolyte of Chayula

- **装备。** 开荒先买高物理单发的弓，优先本地 `% increased Physical Damage` 与 `Adds # to # Physical Damage`，再看箭袋、戒指、手套的物理或混沌点伤。`+投射物技能等级` 以实际技能倍率为准。攻速、额外箭矢、命中率优先解决施加频率和覆盖，再投暴击率与暴击伤害。旧版 `Toxic Quiver` 的中毒几率适合需要额外施加来源的技能。`Plaguefinger` 能让元素伤进入毒底数，但佩戴者无法施加元素异常。`Voltaxic Rift` 则把闪电转为混沌，并让混沌命中贡献感电。 [物品词缀](https://poe2db.tw/us/Bows) · [Toxic Quiver](https://poe2db.tw/us/Toxic_Quiver) · [Plaguefinger](https://poe2db.tw/us/Plaguefinger) · [Voltaxic Rift](https://poe2db.tw/us/Voltaxic_Rift)
- **主技能与循环。** Pathfinder 常以 `Poisonburst Arrow`、`Herald of Plague` 和 `Bursting Plague` 清图。打首领用 `Toxic Growth`，再用 `Gas Arrow` 或毒爆引爆毒囊，同时铺 `Vine Arrow`、`Despair` 和 Withered。`Spiral Volley` 是另一种清图核心，`Poison III` 提供施加，`Corrosion + Armour Break III + Resonance` 把破甲产出的耐力球转换为狂怒球，供螺旋齐射消耗。`Corrosion` 在这里负责供球和命中联动。Chayula 路线也会用 `Plague Bearer` 引爆毒囊，并借紫火残迹和 `Archon of Chayula` 放大输出。 [毒爆箭 Pathfinder](https://maxroll.gg/poe2/build-guides/poisonburst-arrow-pathfinder) · [螺旋齐射 Pathfinder](https://maxroll.gg/poe2/build-guides/spiral-volley-poison-pathfinder) · [毒爆箭 Chayula](https://maxroll.gg/poe2/build-guides/poisonburst-arrow-acolyte-of-chayula-build-guide)
- **辅助取舍。** `Poison I–III` 补普通命中的施加率，III 对流血目标另有强度收益。`Deadly Poison II` 用 **30% less 命中伤害**换 **100% more 毒强度**。对由普通命中生成、其他条件固定的毒，按这份 PoB 计算链为 `0.7 × 2 = 1.4` 倍单层；特殊技能看对应分段。`Escalating Poison` 增加一层上限并缩短时长，能稳定多挂一层时收益最大。`Fork`、`Bursting Plague` 优先改善清图。`Toxic Growth` 的常见单体候选包括 `Concentrated Area`、`Deadly Poison II`、`Arakaali's Lust`，高暴击版本再比较 `Garukhan's Resolve`。 [Poison III](https://poe2db.tw/us/Poison_III) · [Deadly Poison II](https://poe2db.tw/us/Deadly_Poison_II) · [Escalating Poison](https://poe2db.tw/us/Escalating_Poison) · [Chayula 连法](https://maxroll.gg/poe2/build-guides/poisonburst-arrow-acolyte-of-chayula-build-guide)
- **升华的叠层账。** `Overwhelming Toxicity` 使可同时生效的毒层数翻倍，并给 **50% less Poison Duration**。Maxroll 的 Pathfinder 正文仍写 35%，这里采用与 PoE2DB 一致的 0.5 天赋快照。额外上限、技能自带时长和真实施加频率一起算，满层伤害与首领移动时的持续伤害分开看。 [PoE2DB 节点](https://poe2db.tw/us/Overwhelming_Toxicity) · [0.5 天赋快照](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/TreeData/0_5/tree.lua#L74718)

## 无限叠毒长矛 · 夏乌拉瘟疫使者

技能以英文名 **Plague Bearer** 为准，简中为「瘟疫使者」，繁中为「病疫之難」。这套 0.5.5 构筑用长矛在目标身上叠许多层小毒，再用蓄满的瘟疫使者打一发高强度新星。 [简中技能](https://poe2db.tw/cn/Plague_Bearer) · [繁中技能](https://poe2db.tw/tw/Plague_Bearer)

1. **快速叠层并蓄毒。** 旧版 `Splinter of Lorrata`（罗瑞塔的破片）让这把武器的命中必定中毒，且由它施加的毒可以同时无限层生效。`Spearfield` 是常见的多次命中手段。瘟疫使者同时蓄入预期毒伤的 **4%**，未计品质的 20 级储量上限是 **15,257**。蓄力条和目标身上的毒层各自计算，打满蓄力条时，还要留意准备引爆的目标身上有多少未过期的毒。 [旧版长矛](https://poe2db.tw/cn/Splinter_of_Lorrata) · [Spearfield](https://poe2db.tw/us/Spearfield) · [旧版蓄毒数据](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/Data/Skills/act_dex.lua#L5526)
2. **带 `Arakaali's Lust`（阿拉卡力的欲望）释放。** 旧版新星把储量转为物理基础伤害，命中必定施加一层新的毒。这个血脉辅助按**被命中的目标**身上已有的毒层，每层给这次击中 **8% more**。GGG 确认旧版实际封顶是 **40 层**，所以满层时这一项为 `1 + 40 × 8% = 4.2×`。这次大击中又是新星毒的底数。英文和繁中提示写的是 40% more，旧 PoB 也按提示封顶，复盘实战应以 GGG 的修复说明为准。释放会花掉储量，新星自己施加的毒也不会回填这次循环的储量。 [血脉辅助简中](https://poe2db.tw/cn/Arakaalis_Lust) · [旧版 PoB 辅助实现](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/Data/Skills/sup_dex.lua#L375) · [旧版新星数据](https://github.com/PathOfBuildingCommunity/PathOfBuilding-PoE2/blob/85a2b8dbe5b4/src/Data/Skills/act_dex.lua#L5647) · [GGG 1.0 修复说明](https://pathofexile2.com/community/post/683)
3. **用升华和辅助压缩爆发窗口。** 夏乌拉紫焰提供额外混沌伤，`Archon of Chayula` 提供物理、混沌增伤和 Withered。`Deadly Poison II` 放大新星毒的强度，`Tacati's Ire`（塔卡提之怒）每点怒火令该毒伤害生效快 **2%**，把伤害压进更短的时间。若能先把目标完全破甲，`Exploit Weakness` 还可消耗破甲换一次增伤。Forbidden Rites 榜单同装备、升华和技能筛选的 164 个角色中，瘟疫使者连了 Arakaali 的有 132 个，连了 Tacati 的有 103 个。 [夏乌拉升华用法](https://maxroll.gg/poe2/build-guides/poisonburst-arrow-acolyte-of-chayula-build-guide#ascendancy-header) · [Tacati](https://poe2db.tw/cn/Tacatis_Ire) · [实际角色筛选](https://poe.ninja/poe2/builds/forbiddenrites?items=Splinter+of+Lorrata&class=Acolyte+of+Chayula&spiritgems=Plague+Bearer)

**1.0 同时动了三个环节。** 罗瑞塔的无限叠毒改成施加 `Necrotic Poison`。Arakaali 的上限修正为 **40% more**，5 层就到顶。瘟疫使者改按当前生效的毒强度逐步蓄入，释放伤害无法再缩放，且改为施加 `Necrotic Poison`。因此旧版的「叠到 40 层，再用血脉把储量放大成一发」不能直接迁移。 [GGG 1.0 正式版蓝贴](https://pathofexile2.com/community/post/683)

## 长矛流血 · Rake Amazon

- **装备。** 先做高物理单发的长矛，本地物理百分比与物理点伤优先；亚马逊再关注**武器上的命中值**，`Penetrate` 可以把它转为攻击物理点伤，`Critical Strike` 则让溢出的命中率带来暴击。戒指和手套的物理点伤、适用的近战技能等级、流血强度和暴击伤害都值得比价。`Venopuncture` 同时给物理点伤、流血几率与强度，`Ryslatha's Coil` 拉宽物理攻击伤害区间，提高抽到大流血的上限。 [长矛词缀](https://poe2db.tw/us/Spears) · [Amazon](https://poe2db.tw/us/Amazon) · [Venopuncture](https://poe2db.tw/us/Venopuncture) · [Ryslatha's Coil](https://poe2db.tw/us/Ryslathas_Coil)
- **主技能与循环。** 旧版 `Rake` 自带流血、**100% more 流血强度**，突进距离另给伤害倍率。用 `Disengage` 拉开距离，`Spearfield` 清图、产怒并挂工具减益。`Bloodhound's Mark` 把 Blood Loss 转化为重晕积累，配合 `Rupture` 在打中重晕目标时恶化流血。留 `Blood Hunt` 给已有足够 Blood Loss 的目标，优先卡 `Predatory Instinct` 弱点窗口。它会消耗流血，爆发造成的生命损失为消耗 Blood Loss 的 **25%**。清图可用 `Herald of Blood` 串爆。 [Rake Amazon 攻略](https://maxroll.gg/poe2/build-guides/bleed-rake-amazon-build-guide) · [Rake](https://poe2db.tw/us/Rake) · [Blood Hunt](https://poe2db.tw/us/Blood_Hunt)
- **辅助取舍。** `Deep Cuts II` 和毒版对应，**30% less 命中、100% more 流血强度**，其常规单层模型同为 `1.4` 倍。`Brutality II` 提供 **30% more 物理伤害**，适合纯物理的施加段；`Momentum` 要达到移动门槛再计收益。`Concoct II` 消耗生命药剂充能换强度，适合有续航的爆发窗口。`Bleed I–III` 用于缺施加率的副技能，`Bleed IV` 会阻止被辅助攻击造成流血，更适合挂 `Incision` 或打已流血目标的副技能。 [Deep Cuts II](https://poe2db.tw/us/Deep_Cuts_II) · [Brutality II](https://poe2db.tw/us/Brutality_II) · [Momentum](https://poe2db.tw/us/Momentum) · [Concoct II](https://poe2db.tw/us/Concoct_II) · [Bleed IV](https://poe2db.tw/us/Bleed_IV)

`Swift Affliction I/II` 的增伤明确只适用于**非异常持续伤害**，例如 `Vine Arrow` 自身的混沌 DoT。拿它辅助施毒或流血时，适用的异常持续时间反而会缩短。比较两套装备或连法时，至少记录 **单层 DPS、有效时长、实际层数或恶化覆盖**，另外列出毒囊、瘟疫爆炸及 `Blood Hunt` 的独立收益。 [Swift Affliction II](https://poe2db.tw/us/Swift_Affliction_II) · [Blood Loss](https://poe2db.tw/us/Blood_Loss)
