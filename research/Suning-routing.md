# 苏宁易购：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.suning.com` → `🛍️ 苏宁易购`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id424598114)：苏宁易购国区条目的隐私入口在 `sale.suning.com`，这里只核对链接主机，未验证政策正文。
- [苏宁易购官网](https://www.suning.com/)：匿名 HTTP 200，公开首页有苏宁易购 App 入口，也展示其他业务。HTML 声明 `passport.suning.com`、`shopping.suning.com`、`order.suning.com`、`res.suning.cn` 等别域，未访问业务或加载资源。

- [苏宁易购官网](https://www.suning.com/)的公开 HTML 将商品分类和任性付分别链接到 `list.suning.com` 与 `rxf.suning.com`；仅核对导航，未访问目标、操作支付或金融服务。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅官网主机全部路径随组，包括可能出现的其他产品与金融服务介绍。另域账号、商品、订单、购物车、隐私和素材请求保留原路由。未访问账号、下单、支付、办理金融业务、下载或实测原生 App 流量。另域商品分类 `list.suning.com` 与任性付入口 `rxf.suning.com` 各自保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`suning.com`、`sale.suning.com`、`reg.suning.com`、`passport.suning.com`、`my.suning.com`、`order.suning.com`、`shopping.suning.com`、`product.suning.com`、`search.suning.com`、`res.suning.cn`、`image1.suning.cn`、`list.suning.com`、`rxf.suning.com`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`list.suning.com` 为 `ChinaMax → 🇨🇳 China-Global`；`rxf.suning.com` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `www.suning.com` and its paths are covered, including any on-host product or financial-service promotions. Separate account, product, cart, order, privacy and asset hosts keep their routes. Sign-in, shopping, payments, financial services, downloads and native traffic were not tested.

The separate category site `list.suning.com` and the finance navigation destination `rxf.suning.com` retain their respective routes.
