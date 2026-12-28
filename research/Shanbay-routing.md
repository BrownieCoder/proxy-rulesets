# 扇贝单词英语版：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,web.shanbay.com` → `🐚 扇贝单词英语版`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id698013609)：扇贝单词英语版。商店隐私链接为 [扇贝隐私入口](http://www.shanbay.com/help/about/privacy)，匿名 GET 首跳 HTTP 301 至同主机 HTTP 带尾斜杠路径，后者 302 至 [扇贝帮助](https://web.shanbay.com/web/help/iiedq/tytoq)，落地 HTTP 200、标题为扇贝帮助，未据此声称获得政策正文。[扇贝官网](https://www.shanbay.com/) 与 `https://shanbay.com/` 均返回 302 至 [扇贝英语公开首页](https://web.shanbay.com/web/main)，落地 HTTP 200、无 Location，正文明确介绍扇贝单词英语版及其他学习产品。目标 [根页](https://web.shanbay.com/) 单独 GET 返回 404，实际依据是同主机 `/web/main` 页面，而非根页可用性。
- 首页 HTML 的 link/script/img 标签声明 `assets.baydn.com`、`assets0.baydn.com`、`media-image1.baydn.com`；静态配置另列 `apiv3.shanbay.com`、`sa.shanbay.com`、`sentry.17bdc.com`，未调用。`shanbay.com`、`www.shanbay.com` 为上面的实测首跳。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`web.shanbay.com` 的全部路径随组，包括同主机阅读、听力口语、帮助和可能存在的账号入口，并非单词 App 专用。裸域及 www 首跳独立匹配，跳转至该主机才进入新组；另域资源及静态配置所列主机保持原路由。未登录、同步词库、上课、下载或实测原生流量。 `/web/main` 与同主机帮助页均随组；浏览器监测、分享及帮助素材主机各自匹配，保留独立的 Sentry 对照。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [扇贝英语首页](https://web.shanbay.com/web/main)、[扇贝帮助页](https://web.shanbay.com/web/help/iiedq/tytoq)。首页与帮助页的 `browserApm.url` 均声明 apm.shanbay.com；首页 `wechat.shareHosts` 另列 17bdc.com，帮助页脚本与资源标签含 static.baydn.com。仅核对公开静态配置，未启动监测、加载资源或分享。

新增排除对照（3 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`apm.shanbay.com`、`17bdc.com`、`static.baydn.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`shanbay.com`、`www.shanbay.com`、`assets.baydn.com`、`assets0.baydn.com`、`media-image1.baydn.com`、`apiv3.shanbay.com`、`sa.shanbay.com`、`sentry.17bdc.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `web.shanbay.com` are covered, including reading, listening, speaking, help and possible account pages. The host is shared across products: its root returned 404, while the official public landing page at `/web/main` returned 200. Bare and www requests retain their routes before redirecting here. Other assets and statically declared hosts are separate. No sign-in, vocabulary sync, lessons, downloads or native traffic tested. The `/web/main` landing page and on-host help page match this group. Browser monitoring, sharing and help assets retain separate routes. Only static declarations were checked; no monitoring, external resources or sharing was triggered. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
