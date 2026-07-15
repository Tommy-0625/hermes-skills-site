# Amazon 全类目扫描 & 数据驱动选品工作流

## 触发条件

用户说：全类目都要看 / 按销量选类目 / 按搜索量选类目 / 帮我选类目

## 工作流

### 1. 获取全类目 New Releases URL 清单

从 New Releases 首页（`/gp/new-releases/`）的 JS 获取：

```js
const allLinks = document.querySelectorAll('a');
const catMap = {};
allLinks.forEach(a => {
  const href = a.getAttribute('href') || '';
  const text = a.textContent.trim();
  if (href.includes('/gp/new-releases/')) {
    const slug = href.split('/gp/new-releases/')[1]?.split('/')[0]?.split('?')[0];
    if (slug && slug !== 'ref' && slug.length > 1 && !slug.includes('ref=') && text.length > 0)
      catMap[text] = slug;
  }
});
JSON.stringify(Object.entries(catMap).slice(0,50));
```

### 2. 筛选跨境电商可用的类目

排除：Books, Audible, CD & Vinyl, Digital Music, Movies & TV, Clothing Shoes & Jewelry, Grocery & Gourmet Food, Whole Foods Market, Digital Educational Resources, Kindle Store

保留（23个类目）：Amazon Devices, Appliances, Apps & Games, Arts Crafts, Automotive, Baby, Beauty, Camera & Photo, Cell Phones, Collectible Coins, Computers, Electronics, Handmade, Home & Kitchen, Kitchen & Dining, Musical Instruments, Office Products, Patio Lawn & Garden, Pet Supplies, Smart Home, Sports & Outdoors, Tools & Home Improvement, Toys & Games, Unique Finds, Video Games

### 3. 数据提取（各类目依次导航，不并行）

每个类目依次：
1. `browser_navigate(url)` → NR 类目页
2. `browser_scroll(direction='down')` → 触发懒加载
3. `browser_console(expression="document.body.innerText.substring(2500, 10000)")` → 提取文本

### 4. 数据分级规则

从提取文本中解析每个产品的：排名、标题、评价数、价格、评分。

```
#1
Product Title Here
4.5 out of 5 stars
1,124
$47.49
```

分级标准：
- **第一梯队（强烈推荐）**：评价 ≥ 200、价格 $10-80、类目符合跨境物流（小件/轻件）、同品类多品扎堆上榜
- **第二梯队（可关注）**：评价 50-200、价格 $8-120、季节性趋势明显
- **第三梯队（待分析）**：评价 < 50、品类太大需进一步拆分

### 5. 输出报告格式

保存到 `outputs/reports/YYYY-MM-DD-category-analysis.md`

```
# Amazon 全类目 New Releases 扫描报告 - YYYY-MM-DD

## 全类目高潜力品类筛选

### 第一梯队（强烈推荐）
| 类目 | 推荐理由 | 代表品 | 参考价带 |

### 第二梯队（可关注）
| 类目 | 推荐理由 | 参考价带 |

### 第三梯队（需进一步分析）
| 类目 | 说明 |

## 已扫描类目详细数据

## 结论：推荐关注的类目
按「亚马逊验证热销 → Ozon可复制 → 供应链匹配」排序
```

### 6. 注意事项

- Amazon New Releases 页面切换类目不触发 CAPTCHA，可以连续扫几十个类目
- 部分类目（如 Sports & Outdoors 在世界杯期间）会被赛事产品淹没（卡贴、水壶），排除这些非长期品类
- 评价数少但有多个同品类新品同时上榜 = 蓝海信号，值得关注
- 评价数高（>500）但只有1-2个品 = 红海信号，需差异化成度
- 用 `browser_scroll` 触发懒加载后，如果数据显示不全，尝试把 substring range 扩大到 15000
