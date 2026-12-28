# 墨墨背单词：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.maimemo.com` → `🧠 墨墨背单词`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id888483369)：墨墨背单词。商店隐私链接为 [墨墨隐私政策](https://www.maimemo.com/privacy)，匿名 GET HTTP 200、正文明确列出墨墨背单词 iOS、Android 与鸿蒙版本。[官网](https://www.maimemo.com/) 匿名 GET HTTP 200、无 Location，标题为墨墨背单词，首页静态 App Store 链接 id888483369 与商店一致。`https://maimemo.com/` 根页也返回 200、无 Location，未观察到裸域至 www 的服务端重定向。
- 官网公开 href 含 `app.eduyun.cn`、`tc-apis.maimemo.com`、`cdn-by.maimemo.com` 与 `itunes.apple.com`；静态 APIROOT 声明 `api.maimemo.com`，未调用。`maimemo.com` 为独立观测的裸域。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`www.maimemo.com` 全部路径随组，包括政策、学习介绍及可能存在的账号、词库、测试与购买入口。裸域本次无跳转，另域公开链接、接口声明和安装资源均独立匹配，`itunes.apple.com` 保持 Apple。未登录、测词、查询词库、调用接口、购买、下载或实测原生流量。 同主机 `/pages/openapi-demo/` 开放接口演示页随组；另域帮助、开放平台、账号签发与图片资源分别选路。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [墨墨官方开放平台说明](https://memodocs.maimemo.com/docs/open/)、[同主机公开演示页](https://www.maimemo.com/pages/openapi-demo/)。公开说明在 memodocs.maimemo.com，另列开放平台 open.maimemo.com、身份签发方 accounts.maimemo.com 与图片主机 memodocs-files.maimemo.com。公开说明链接指向同主机 `/pages/openapi-demo/`，匿名 GET 200，标题显示为演示页面。只核对帮助声明和页面标题，不执行演示、签发凭据或调用 API。

新增排除对照（4 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`memodocs.maimemo.com`、`open.maimemo.com`、`accounts.maimemo.com`、`memodocs-files.maimemo.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`maimemo.com`、`app.eduyun.cn`、`tc-apis.maimemo.com`、`cdn-by.maimemo.com`、`api.maimemo.com`。
- `Apple → 🍎 Apple`：`itunes.apple.com`、`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `www.maimemo.com` are covered, including policy, study and possible account, vocabulary, test and purchase pages. The bare host returned its own page without redirect. Separate links, declared API and distribution hosts keep their routes, including Apple for `itunes.apple.com`. No sign-in, vocabulary testing, API calls, purchases, downloads or native traffic tested. The public `/pages/openapi-demo/` page is on the same host and matches this group. Help, developer platform, identity issuer and documentation assets use separate hosts. No demo was run, credentials issued or API called. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
