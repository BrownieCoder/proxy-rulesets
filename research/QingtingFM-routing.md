# 蜻蜓FM：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,www.qtfm.cn` → `🎧 蜻蜓FM`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id506685538)：主版蜻蜓FM条目所列开发者网站为 `www.qingting.fm`，隐私入口在 `sss.qingting.fm`。
- [蜻蜓FM官网](https://www.qtfm.cn/)：旧开发者网站匿名返回 302 至此；实际落地 HTTP 200。公开页面声明 `admin.qingting.fm`、`open.qingting.fm`、`sss.qtfm.cn`、`pic.qtfm.cn` 等别域链接和素材，未访问目的地。

- [旧官网裸域](https://qingting.fm/) 的公开入口跳转至 `www.qtfm.cn`；[旧移动站](https://m.qingting.fm/) 仍显示独立移动页面。仅核对公开入口，未收听节目。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

新官网主机全部路径随组；旧官网（含裸域）的初始请求和另域移动站保持原路由；跳转落地 `www.qtfm.cn` 时进入新组，另域政策、主播、开放平台、素材和支付入口独立匹配。未登录、收听节目、访问主播功能、付费、下载或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`www.qingting.fm`、`sss.qingting.fm`、`sss.qtfm.cn`、`admin.qingting.fm`、`open.qingting.fm`、`pic.qtfm.cn`、`m.qtfm.cn`、`pay.qtfm.cn`、`qingting.fm`、`m.qingting.fm`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.qtfm.cn` and its paths are covered. Initial legacy-site requests (including `qingting.fm`) and `m.qingting.fm` retain their routes; the redirect destination `www.qtfm.cn` uses the new group. Separate policy, creator, open-platform, asset and payment hosts retain their routes. No sign-in, listening, creator activity, payment, downloads or native traffic were tested.
