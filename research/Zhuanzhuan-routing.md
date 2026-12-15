# 转转：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.zhuanzhuan.com` → `♻️ 转转`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1002355194)：转转国区条目所列隐私入口位于另域 `m.zhuanzhuan.com`。
- [转转官网](https://www.zhuanzhuan.com/)：匿名 HTTP 200 静态品牌页面；实际声明 `s1.zhuanstatic.com` 样式与脚本，`app.zhuanzhuan.com` 只见 DNS 预取标签，不代表已调用。
- [转转公开用户协议](https://m.zhuanzhuan.com/platform/zzapppages/zzothers/xieyi.html?isreplaced=1)：公开协议将 `www.zhuanzhuan.com` 与转转 App 同列为平台入口，未访问账户或业务接口。

- 转转[联系页](https://www.zhuanzhuan.com/contact.html)的 favicon 标签与[协议页](https://www.zhuanzhuan.com/deal.html)的样式表标签均声明 `img.58cdn.com.cn`；未加载这些资源。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组；另域隐私、独立客户端主机和静态资源不随组。仅核对静态网页与公开协议，未渲染网页、查看商品、登录、交易、使用回收服务或验证原生 App 流量。联系页的图标引用和协议页的样式引用均在另域 `img.58cdn.com.cn`，保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`zhuanzhuan.com`、`m.zhuanzhuan.com`、`app.zhuanzhuan.com`、`s1.zhuanstatic.com`、`www.goofish.com`、`www.jd.com`、`img.58cdn.com.cn`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`img.58cdn.com.cn` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `www.zhuanzhuan.com` and its paths are covered. The separate privacy, client and asset hosts retain their routes. Only static HTML and the public agreement were inspected; rendering, listings, sign-in, transactions, recycling and native traffic were not tested.

The contact page’s icon and agreement page’s stylesheet on `img.58cdn.com.cn` retain their existing route.
