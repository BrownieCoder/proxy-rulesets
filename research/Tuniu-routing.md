# 途牛旅游：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,www.tuniu.com` → `🧭 途牛旅游`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id447313708)：途牛旅游主 App（非 PRO）；产品说明列出 `www.tuniu.com` 为官网，并列出另域微博；开发者网站和隐私入口使用 `m.tuniu.com`。
- [途牛旅游官网](https://www.tuniu.com/)：匿名初始请求本轮仅返回 HTTP 202，未取得可读正文，无成功访问或实际业务验证声明。
- [商店所列移动入口](https://m.tuniu.com/)：开发者网站链接另在移动主机，本轮未取得可读的移动页面或政策正文；不纳入本规则。

- [途牛帮助中心](https://help.tuniu.com/help/)与[途牛通行证](https://passport.tuniu.com/)为独立的公开页面；只查看页面名称，未登入账号、提交任何信息或验证业务。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，另域移动站、商店隐私入口、微博、帮助中心、账号入口和其他旅游平台保持原路由。本轮匿名官网仅返回 202，未取得可读正文；未登录、搜索、预订、定位、支付、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`tuniu.com`、`m.tuniu.com`、`weibo.com`、`apps.apple.com`、`www.mafengwo.cn`、`www.ctrip.com`、`www.qunar.com`、`help.tuniu.com`、`passport.tuniu.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.tuniu.com` and its paths are covered. The separate mobile site, store-listed privacy entry, Weibo, help center (`help.tuniu.com`), account entry (`passport.tuniu.com`) and other travel services retain their routes. This anonymous homepage request returned 202 without readable content; sign-in, searches, bookings, location, payments, downloads and native traffic were not tested.
