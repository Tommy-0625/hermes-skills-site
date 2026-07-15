# Reddit Product Research for Cross-Border E-Commerce

> 📅 Last updated: 2026-07-08
> 👤 Audience: Tommy（老板风格 — 只要结果，不要过程）
> 🎯 Output format: 先给结论表格 → 原因/障碍 → 方案A/B/C

## Core Subreddits for Product Discovery

| Subreddit | Type | Best For |
|-----------|------|----------|
| r/AmazonFind | Finds/Deals | What's trending on Amazon NOW, viral finds |
| r/Gadgets | Discussion | Tech product trends, new device buzz |
| r/TikTokMadeMeBuy | Viral Products | Products breaking out on TikTok Shop |
| r/BuyItForLife | Quality Goods | High-margin durable products, evergreen |
| r/dropship | Seller Community | "I'm making X/month with Y product" posts |
| r/ecommerce | Seller Community | Market trends, product category discussions |
| r/WhatIsThisProduct | Demand Signal | People looking for specific products they can't find |
| r/ProductPorn | Visual Discovery | Well-shot product photography, design trends |
| r/homeowners | Lifestyle | Home/garden/outdoor product needs (seasonal) |
| r/dogs / r/puppy101 | Pet Niche | Pet product needs (cooling mats, feeders, toys) |
| r/DeskSetup / r/battlestations | Desktop/Gaming | Desk accessories, cable management, RGB |

## Reddit Access Status (July 2026 — Cloudflare全面封锁)

**Current status:** Reddit has fully deployed Cloudflare Bot Management. All programmatic access is blocked:
- `www.reddit.com` (new UI) → Cloudflare JS challenge → blocked
- `old.reddit.com` → Cloudflare challenge → blocked
- `.json` API endpoint → Cloudflare challenge → returns HTML block page with CSS-injected HTML (not JSON)
- `.rss` feed → Same
- `oauth.reddit.com` (Reddit API v1) → Requires valid OAuth token + API key, but even then, Reddit's Bot Management may still challenge
- **curl with modern User-Agent:** Also blocked — returns Cloudflare HTML block page
- **Browserbase (non-residential):** Also blocked — returns "You've been blocked by network security"
- **Reddit's `hot.json` endpoint with anything:**
  ```
  curl -sL "https://www.reddit.com/r/dropship/.json?limit=50" -H "User-Agent: Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
  ```
  Returns ~190KB of Cloudflare CSS theme variables + JS challenge. No JSON, no data.

**What actually worked:** Nothing from this agent's current setup. Even Browserbase (non-residential) couldn't bypass.

**User-facing phrasing when blocked (no process narration):**
```
Reddit被Cloudflare挡死了，API和浏览器都被封。
你给代理地址或API Key我就通。
```

## Solution Options to Give the User (方案A/B/C template)

When user asks for Reddit data and it's blocked, give them exactly these options:

### 方案A: HTTP代理（最快）
- 用户买一个 residential proxy 服务，给你代理地址，直接配上去就能访问Reddit + Ozon + 所有被墙网站
- 推荐服务：BrightData / Smartproxy / IPRoyal
- 用户需要给你：代理地址（格式 `http://user:pass@host:port`）

### 方案B: Reddit API Key（免费但受限）
- 用户在 reddit.com/prefs/apps 创建一个"script"类型应用
- 给 client_id 和 client_secret
- 优点：免费；缺点：只能调API不能浏览网页，且受rate limit

### 方案C: 手动分享链接
- 用户直接甩几个Reddit帖子链接过来
- 我逐个分析内容

## When All Options Fail: Fallback Sources

If user can't/won't provide any of the above, redirect to:

1. **Exploding Topics (explodingtopics.com)** — Works without proxy, good for product trend discovery. Has search volume + growth % + description. Not Reddit-specific but captures the same trending products. **Confirmed working June 2026 — fully browser-accessible.**
2. **Amazon Best Sellers** — Can navigate via browser, though heavy pages may truncate. Check specific category pages (electronics, home) for better signal.
3. **Google Trends (trends.google.com)** — Browser-accessible. Filter by "Past 7 days" + Shopping/Technology/Beauty category.
   **⚠️ Major caveat (2026 Q3):** During event-heavy periods (World Cup, holidays), Google Trends Shopping/Technology categories are DOMINATED by event-related searches (team names, player salaries, game results). Even category filtering doesn't help — it pollutes all categories. Expect to find mostly:
   - Sports merchandise branding
   - Celebrity/sponsorship-related items
   - Game release news (PlayStation, Nintendo leaks)
   These are NOT useful for cross-border e-commerce product selection. Inform the user and move directly to alternative sources.
4. **Industry knowledge** — For Tommy's niches (3C, small appliances, cooling fans, bug zappers, smart watches), list known seasonal patterns. Mark as 行业经验预估.

## Search Engine Workaround (partially functional)

If Reddit is blocked directly, use search engines:
```
site:reddit.com/r/AmazonFind best gadget 2025
site:reddit.com/r/TikTokMadeMeBuy mosquito lamp
site:reddit.com "I bought" "aliexpress" "worth it"
```

**Limitation:** All major search engines (Google, DuckDuckGo, Bing) also trigger CAPTCHA after ~5 queries from non-residential IPs.

## Fallback: Industry Knowledge Templates

When both Reddit and search engines are blocked, use these known patterns:

### Current Seasonal Trends (July 2026 — Northern Hemisphere Summer)

- **Peaking:** Neck fans (June-August peak), handheld fans, bug zappers/mosquito lamps (May-September), portable camping fans, cooling gadgets
- **Rising:** Pet cooling products (cooling mats, cooling vests for dogs), outdoor bug repellent devices, back-to-school supplies (August), solar-powered gadgets
- **Declining:** Star projectors (peaked Nov-Feb), humidifiers, heated blankets
- **Stable:** Car accessories, desk organization, kitchen gadgets, phone accessories, power banks (20K mAh trending +104%)
- **Hot niches spotted in 2026 Q3:** Grounding shoes (+88%), lion's mane supplements (+49%), glass straws (+85%), cat toothpaste (+230%)
- **Amazon-only brand explosion:** Niashot (clothing) saw +9900% growth on Amazon in early 2026

### Proven Product Research Flow (for when access works)
1. Scan r/AmazonFind top posts (past year) → note recurring products
2. Search r/dropship for "monthly sales" posts → validate with real seller numbers
3. Cross-reference with r/WhatIsThisProduct → identify latent demand
4. Check r/ecommerce for market discussion → understand competitive landscape
5. Search r/Gadgets for recent "best X" threads → product comparison data
6. Finally, price-check on Amazon via web search to validate price band
