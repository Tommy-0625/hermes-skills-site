# Amazon 搜索结果页 JS 提取模板

## 按BSR排序搜索
```
https://www.amazon.com/s?k={KEYWORD}&s=exact-aware-popularity-rank
```

## JS提取脚本（browser_console中执行）

```js
let items = document.querySelectorAll('[data-component-type="s-search-result"]');
Array.from(items).slice(0,15).map(item => {
  let titleEl = item.querySelector('h2 a');
  let title = titleEl ? (titleEl.getAttribute('aria-label') || titleEl.textContent.trim()) : '';
  let linkEl = item.querySelector('h2 a');
  let link = linkEl ? linkEl.href : '';
  let priceEl = item.querySelector('.a-price .a-offscreen');
  let price = priceEl ? priceEl.textContent.trim() : '';
  let ratingEl = item.querySelector('.a-icon-alt');
  let rating = ratingEl ? ratingEl.textContent.trim() : '';
  let reviewsEl = item.querySelector('[data-cy="reviews-block"]');
  let reviews = reviewsEl ? reviewsEl.textContent.trim() : '';
  let asin = item.getAttribute('data-asin') || '';
  return {asin, title, price, rating, reviews, link};
})
```

## 注意事项

- Amazon 页面渲染后，title 可能在 `aria-label` 中而不是直接文本
- price 在 `.a-offscreen` 中提取
- reviews 如显示"60K+ bought in past month"表示月销
- BSR 排名在搜索结果页通常不显示，需要点进详情页
- 按BSR排序比按Newest排序更容易看到真实市场数据
