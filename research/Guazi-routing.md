# 瓜子二手车：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.guazi.com` → `🚗 瓜子二手车`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：瓜子二手车](https://apps.apple.com/cn/app/id990531994) 的应用介绍明确列出官网 `www.guazi.com`，开发者隐私政策入口另指 `zero-page.guazi.com`。`apps.apple.com` 是商店主机。
- [瓜子二手车官网](https://www.guazi.com/) 匿名 HTTPS GET HTTP 200、无 Location，标题为瓜子二手车交易平台，HTML 含 App 下载介绍；HTTPS 裸域 `guazi.com` 首跳 301 至 www。首页实际声明 `ar.guazi.com`、`cs.guazi.com`、`de.guazi.com`、`en.guazi.com`、`es.guazi.com`、`fr.guazi.com`、`pl.guazi.com`、`pt.guazi.com`、`ru.guazi.com` 等独立链接主机；资源或页面标签声明 `m.guazi.com`、`hm.baidu.com`、`image-pub.guazistatic.com`、`image-public.guazistatic.com`、`sta.guazistatic.com`。仅记录静态声明，不推断地区服务可用性。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

同一官网主机上的所有路径均随组，包括车辆展示及可能存在的账号、咨询、买卖和金融服务入口。裸域 `guazi.com` 首跳保持原策略，跳转落地 www 后进入新组。另域移动站、多语言链接、政策、图片、统计资源及商店各自选路。未查看车辆详情、询价、提交资料、交易、下载或实测原生 App。 另域推送脚本声明单独匹配；结构化数据中的 `@context` 只是元数据，不证明发生网络请求。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [瓜子二手车公开首页](https://www.guazi.com/)。公开首页内联代码为动态创建的脚本声明 `lf1-cdn-tos.bytegoofy.com/goofy/ttzz/push.js`；zhanzhang.baidu.com 仅见于 JSON-LD 的 `@context` 元数据，不能据此认定浏览器请求。未运行脚本、触发推送或访问车源详情。

新增排除对照（2 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`lf1-cdn-tos.bytegoofy.com`、`zhanzhang.baidu.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`guazi.com`、`m.guazi.com`、`ar.guazi.com`、`cs.guazi.com`、`de.guazi.com`、`en.guazi.com`、`es.guazi.com`、`fr.guazi.com`、`pl.guazi.com`、`pt.guazi.com`、`ru.guazi.com`、`image-pub.guazistatic.com`、`image-public.guazistatic.com`、`sta.guazistatic.com`、`zero-page.guazi.com`。
- `Privacy → REJECT`：`hm.baidu.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only `www.guazi.com` is covered, across all paths including listings and possible account, enquiry, sale and financing pages. The bare domain keeps its route until the redirect lands on www. Separate mobile, language, policy, image, analytics and store hosts retain their routes. Vehicle details, quotes, forms, transactions, downloads and native traffic were not tested. The separately hosted push script is outside this group. The JSON-LD `@context` identifies metadata, not an observed resource request. No script ran or vehicle details were requested. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
