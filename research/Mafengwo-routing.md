# 马蜂窝：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,www.mafengwo.cn` → `🧭 马蜂窝`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id406596432)：马蜂窝国区旅游 App 描述列出官网 `www.mafengwo.cn`；开发者网站实际为 `m.mafengwo.cn`，隐私入口使用同官网主机。
- [马蜂窝官网](https://www.mafengwo.cn/)：匿名入口及同主机商店隐私地址本轮返回 HTTP 202、没有可读正文；域名归属依据为商店说明及另域官方入口，而不是成功访问。
- [马蜂窝手机应用公开介绍](https://m.mafengwo.cn/app/)：商店开发者链接所指的另域公开介绍列出马蜂窝等产品，页面声明 `p1-q.mafengwo.net`、`images.mafengwo.net` 等图片引用。未加载图片或下载。

- [官方联系方式](https://www.mafengwo.cn/s/contactchtml)可检索内容列出 `fengsheng.mafengwo.cn` 社区反馈与 `w.mafengwo.cn` 酒店合作入口；未进入或提交反馈、注册或酒店业务。此公开索引不改变上述匿名请求 202 的观测结论。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括商店所列同主机隐私入口及可能存在的旅游内容。另域移动站、图片、社区反馈及酒店合作入口保留原路由。本轮匿名官网及隐私页均返回 202，未取得可读正文；未验证预订、登录、定位、购买、下载或原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`mafengwo.cn`、`m.mafengwo.cn`、`p1-q.mafengwo.net`、`images.mafengwo.net`、`apps.apple.com`、`www.tuniu.com`、`www.ctrip.com`、`fengsheng.mafengwo.cn`、`w.mafengwo.cn`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.mafengwo.cn` and its paths are covered, including the store-listed same-host privacy entry and any travel content. Off-host mobile and image sites, community feedback (`fengsheng.mafengwo.cn`) and hotel partnership (`w.mafengwo.cn`) retain their routes; only links in the indexed contact page were inspected, with no feedback, registration or hotel activity. Anonymous requests to the homepage and privacy entry both returned 202 without readable content; no booking, sign-in, location, purchases, downloads or native traffic were tested.
