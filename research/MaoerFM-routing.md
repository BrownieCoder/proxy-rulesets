# 猫耳FM：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,www.missevan.com` → `🎧 猫耳FM`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1148465254)：猫耳FM国区主 App（非国际版），开发者网站为 `www.missevan.com`，隐私入口在 `link.missevan.com`。
- [猫耳FM官网](https://www.missevan.com/)：匿名响应 HTTP 200，静态页面声明另域 `fm.missevan.com` 直播、`link.missevan.com` 政策以及 `s1.hdslb.com`、`s1.maoercdn.com` 资源链接，未加载资源。

- [国区隐私政策](https://link.missevan.com/rule/privacy)、[用户协议](https://link.missevan.com/rule/duty)、[会员协议](https://link.missevan.com/rule/vip-agreement)及[国际版隐私政策](https://link.missevan.com/rule/privacy-hk)的公开入口均跨主机跳转至 `www.missevan.com/page/rule/` 下的对应正文；只核对公开跳转和页面。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括国区与国际版共用的政策正文；`link.missevan.com` 政策初始请求保持原路由，落地 `www.missevan.com` 后进入新组。另域直播及静态资源保持原路由。仅核对公开 HTML 和导航，未播放、直播、登录、付费、下载或验证原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`missevan.com`、`link.missevan.com`、`fm.missevan.com`、`s1.hdslb.com`、`s1.maoercdn.com`、`www.qtfm.cn`、`www.ximalaya.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.missevan.com` and its paths are covered. Initial policy requests to `link.missevan.com` retain their route, but the redirected policy texts on `www.missevan.com` use the new group, including shared domestic and international policy paths. Separate live-streaming and asset hosts retain their routes. Only public HTML and navigation were inspected; playback, live streams, sign-in, payments, downloads and native traffic were not tested.
