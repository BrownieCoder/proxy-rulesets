# 1688：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,www.1688.com` → `🛍️ 1688`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id507097717)：1688 买家 App 条目（非商家版），开发者网站为该主机，隐私入口在 `terms.alicdn.com`。
- [1688 公开官网](https://www.1688.com/)：匿名 HTTP 200 的首页 HTML，声明 `m.1688.com`、多个 `alicdn.com` 素材子域以及 `gm.mmstat.com`、`log.mmstat.com` 等引用。仅观察声明，未请求、登录或采购。

- [1688 平台服务条款](https://terms.alicdn.com/legal-agreement/terms/suit_bu1_b2b/suit_bu1_b2b201703271338_74297.html)第 1.2、2.4 节分别列出 `114.1688.com` 服务中心与 `rule.1688.com` 规则频道；只核对条款，未进入客服或业务。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括同主机市场、推广及商家信息。另域移动站、共享资源、隐私政策、追踪请求、服务中心及平台规则频道保留原路由；未查看商品详情、登录、下单、采购、上传、支付、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`1688.com`、`m.1688.com`、`at.alicdn.com`、`g.alicdn.com`、`img.alicdn.com`、`o.alicdn.com`、`gm.mmstat.com`、`log.mmstat.com`、`terms.alicdn.com`、`114.1688.com`、`rule.1688.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.1688.com` and its paths are covered, including any on-site marketplace, promotion and merchant-content paths. Separate mobile, shared asset, privacy and tracking hosts, the service center (`114.1688.com`) and platform rule channel (`rule.1688.com`) retain their routes. No product details, sign-in, purchases, procurement, uploads, payments, downloads or native traffic were tested.
