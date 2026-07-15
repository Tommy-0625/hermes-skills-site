# 品类扫描日志 - 2026年7月

记录每次全品类New Releases扫描发现的品类特征，用于长期判断各品类的新品活跃度趋势。

## 2026-07-10（周五）扫描结果

**扫描顺序：** Electronics → Home & Kitchen → Toys & Games → Sports & Outdoors → Tools & Home Improvement → Beauty & Personal Care

**当天筛选的3款产品（不同品类）：**
1. Hupoaf Bluetooth Speaker (B0FMK792RF) — Electronics — $15.99 — 4.3★ — 216 reviews
2. Klein Tools 32960A Fastbit Screwdriver (B0FM66GSY2) — Tools & Home Improvement — $16.99 — 4.7★ — 351 reviews
3. REVLON Super Lustrous Glass Shine Balm (B0FTQ6B64R) — Beauty & Personal Care — $9.97 — 4.5★ — 6,361 reviews

**各品类新品情况：**

| 品类 | 有评价产品占比 | 最高评分产品 | 备注 |
|------|---------------|-------------|------|
| Electronics | ~15% | Hupoaf Speaker 4.3★/216, DJI RS 5 4.4★/400 | 少数B0F/B0G前缀产品有评价，B0H新品全0评价 |
| Home & Kitchen | <5% | 全部B0H新品，几乎全0评价 | 厨房工具狂潮，大量无品牌厨具listing |
| Toys & Games | ~10% | Giant Rainbow Squishy 5.0★/100, Butter Squishy 3.8★/100 | 少数B0G/B0H产品显示40条评价（可能合并评价） |
| Sports & Outdoors | <5% | BARERUN Toddler Sandals 4.3★（评价数未显示） | 夏季泳具/户外用品占主导，全是0评价B0H |
| Tools & Home Improvement | ~30% | Klein 4.7★/351, LEILUO Blade Set 4.5★（评价未显示） | 品类最活跃！大量B0F/B0G产品有100-400评价 |
| Beauty & Personal Care | ~30% | REVLON 4.5★/6361, iRestore 4.5★/200, etc. | 成熟品牌和大牌新品集中地，评价积累快 |

**关键发现：**
1. Tools & Home Improvement和Beauty & Personal Care是新品评价积累最快的品类——在New Releases中仍然可以找到有100+评价的产品。
2. Electronics虽有知名品牌新品（DJI RS 5），但90%的新listing仍是0评价。
3. Home & Kitchen和Sports & Outdoors在7月夏季被季节性厨房小工具和户外泳具淹没，几乎全是白牌新品。
4. 当搜索页 `[data-cy="reviews-block"] span.a-size-base` 选择器未命中时，不能判定为0评价——Hupoaf在搜索页显示"reviews: ''"但详情页实际有216条评价。
5. 同一品类同质化严重时（Home & Kitchen全部厨房小工具），只选1个候选即可，把品类名额让给内容更丰富的品类。

**对后续扫描的建议优先级排序：**
- ✅ **优先扫描**：Tools & Home Improvement → Beauty & Personal Care → Electronics
- ⚠️ **次选**：Toys & Games、Sports & Outdoors
- ❌ **可跳过**：Home & Kitchen（夏季低价值）、Patio, Lawn & Garden（sign-in墙风险）

## 2026-07-11（周六）扫描结果

**扫描顺序：** Electronics → Tools & Home Improvement → Beauty & Personal Care → Toys & Games → Sports & Outdoors → Home & Kitchen

**当天筛选的3款产品（不同品类）：**
1. DURATECH 2PCS Auto-Loading Utility Knife Set (B0FH4PGXYC) — Tools & Home Improvement — $15.29 — 4.5★ — 83 reviews
2. SMLEGFT Giant Rainbow Squishy Dumpling Toy 4Pcs (B0GZHP1XF2) — Toys & Games — $35.99 — 5.0★ — 2 reviews（详情页核实仅2条评价，搜索页评价数显示有误）
3. DJI RS 5 Combo Gimbal Stabilizer (B0FLKB8TB5) — Electronics — $719.00 — 4.4★ — 771 reviews

**各品类新品情况：**

| 品类 | 有评价产品占比 | 最高评分产品 | 备注 |
|------|---------------|-------------|------|
| Electronics | ~10% | DJI RS 5 4.4★/771, Hupoaf 4.3★/400 | 本质与昨天一致，DJI/Hupoaf两个B0F产品有评价，其余全B0H 0评价 |
| Tools & Home Improvement | ~25% | DURATECH 4.5★/83, Klein Fastbit 4.7★/300, Premium 132-Piece Tool Set 4.8★/300 | 依然是评价积累最快的品类之一。DURATECH作为新品（B0FH）83条评价增速好 |
| Beauty & Personal Care | ~25% | Maison Louis Marie 4.3★/900, Wildling Gua Sha 4.6★/200 | 搜索页混入大量B07/B08老品ASIN，true new releases占比低 |
| Toys & Games | <10% | Giant Rainbow Squishy 5.0★/2, Butter Squishy 3.8★/100 | 几乎全是B0H新品0评价。Giant Rainbow Squishy在搜索页显示"100"但详情页仅2条评价 |
| Sports & Outdoors | <3% | 几乎全0评价B0H | "Happy New Year"系列健身背心（16个变体）充斥Sports页面——大规模变体灰产/铺货 |
| Home & Kitchen | <3% | TeamFar Air Fryer Basket 4.6★（评价数未显示） | 压力锅、蛋糕模、烘焙工具等白牌B0H新品泛滥，全是0评价 |

**关键发现：**
1. **DURATECH Utility Knife是今天最好的潜力爆款信号**——B0FH（2025H2）、83评价、4.5★、$15.29、Auto-Loading功能创新。对比昨天Klein $16.99/4.7★/351评价——DURATECH更值得关注（新品+功能差异化+评价增速快）
2. **Toys的Giant Rainbow Squishy**在搜索页显示"100评价"但详情页仅2——确认了搜索页评价选择器不可靠的问题反复出现
3. **Sports被Happy New Year健身背心（16变体）大规模铺货淹没**——典型的季节性变体灰产，每款$13.99、0评价、仅印花不同
4. **Home & Kitchen再次确认全部白牌B0H 0评价**——压力锅品类突然涌现5+个listing（$139-$351区间），可能是新的热门品尝试
5. **Beauty & Personal Care的New Releases筛选器效果很差**——大量B07/B08老品混合其中，搜索页的"new release"分类信号不纯

**对后续扫描的建议优先级排序：**
- ✅ **优先扫描**：Tools & Home Improvement → Electronics（DJI类的高价专业品值得关注） → Beauty & Personal Care
- ⚠️ **次选**：Toys & Games（squishy类仍有活跃度，但评价数据不可靠）
- ❌ **可跳过**：Sports & Outdoors（季节性铺货淹没）、Home & Kitchen（白牌泛滥）、Patio（sign-in墙）

## 2026-07-15（周二）扫描结果

**扫描方式：** 直接用 `/gp/new-releases/` 路径 + `browser_scroll` + `innerText.substring(2500,15000)` 提取文本数据（路径A，不依赖JS DOM选择器）

**扫描顺序：** Electronics → Home & Kitchen → Sports & Outdoors → Toys & Games → Tools & Home Improvement → Beauty & Personal Care

**当天筛选的3款产品（不同品类）：**
1. 2026 Hd Smart Dynamic 5D Holographic Night Light Projector (B0H7J4KR97) — Tools & Home Improvement — $39.99 — 5.0★ — 4 reviews（新品潜力爆款，星空灯竞争品）
2. GENVU Portable Neck Fan, Max 20H (B0GZSVL85Y) — Home & Kitchen — $26.99 — 4.5★ — 55 reviews（挂脖风扇，有A+有视频）
3. Head Shavers for Bald Men: 7D Floating Electric Razor (B0H5X3H754) — Beauty & Personal Care — $49.99 — 4.8★ — 248 reviews（品牌Cyruzi，BSR #4 in Men's Rotary Shavers）

**各品类新品情况（基于innerText提取）：**

| 品类 | 可用产品特征 | 新品活跃度 |
|------|-------------|-----------|
| Electronics | 排名#1-#30的数据全部通过innerText提取成功，包括标题、评分、评价数、价格。以B0H新品为主，但#6 HAOYUYAN Earbuds (4.9★/237)、#7 ANC Earbuds (4.9★/320)有强评分 | 高 |
| Home & Kitchen | 品类活跃度极高。#4 Meat Thermometer (4.7★/553)、#1 Moving Bags (4.8★/7104)等从低价到中高价覆盖广泛。挂脖风扇品类有3个listing上榜（#16 Vexolta/4.4★/115、#22 ATOPICK/4.6★/101、#23 GENVU/4.5★/55） | 很高 |
| Sports & Outdoors | ❌ 返回sign-in墙，"no hot new releases available" | 不可用 |
| Toys & Games | ❌ 返回sign-in墙，"no hot new releases available" | 不可用 |
| Tools & Home Improvement | #3 5D Holographic Night Light (5.0★/4)是新信号，#6 OLIGHT (4.8★/1221)、#10 Amzrap String Lights (4.7★/1405)有强数据。星空灯品类2个listing上榜（#3 $39.99/5.0★/4、#8 $33.99/4.0★/5） | 高 |
| Beauty & Personal Care | #18 Head Shavers (4.8★/248)跃升至BSR #4。Amazon Essentials Nail Polish Remover (#6/4.6★/39)值得关注。Beetles Nail Tips (#20/4.5★/1327)高评价 | 高 |

**关键发现：**
1. **NR页面innerText提取路径完全可行**——4个可用品类的标题/评分/评价/价格全部通过 `document.body.innerText.substring(2500, 15000)` 提取成功。关键是 **browser_scroll(direction='down')** 触发懒加载后再提取，否则产品数据为空。
2. **Sports & Outdoors和Toys & Games在7月15日也显示sign-in墙**——与7月11日一致，不是偶发现象。后续直接跳过这两个品类。
3. **产品1（5D Holographic Night Light）是直接竞品**——与现有星空灯产品同品类，其"投影膜数量定价阶梯"策略可迁移。
4. **GENVU Neck Fan有完整A+内容** — 检测到5个 `aplus-media-library-service-media` URL，alt text包含8个SEO长尾词。有视频。这是三款中广告策略最成熟的产品。
5. **Cyruzi Head Shaver的品牌名隐藏策略**——品牌名不在标题中出现，标题全部给搜索词（"Head Shavers for Bald Men: 𝟕𝐃 𝐅𝐥𝐨𝐚𝐁𝐢𝐧𝐠..."），ASIN B0H前缀但有248条评价+BSR #4，属于成长型爆款。
6. **ASIN获取流程优化**：NR页面用innerText提取文本数据快速选品 → 切换到搜索页用 `[data-component-type="s-search-result"]` 选择器找对应ASIN → 访问详情页提取完整数据。三个步骤各自使用最优页面类型。

**对后续扫描的建议优先级排序（2026-07-15更新）：**
- ✅ **优先扫描**：Electronics → Tools & Home Improvement → Home & Kitchen → Beauty & Personal Care
- ❌ **已弃用**：Sports & Outdoors（sign-in墙）、Toys & Games（sign-in墙）、Patio Lawn & Garden（已知sign-in墙）
- 💡 **流程建议**：先用 `/gp/new-releases/` 路径+innerText快速扫4个可用品类 → 从innerText文本中筛选候选产品 → 到搜索页找ASIN → 到详情页提取完整数据
