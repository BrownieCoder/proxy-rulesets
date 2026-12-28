# 春秋航空：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.ch.com` → `✈️ 春秋航空`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：春秋航空](https://apps.apple.com/cn/app/id460033035)：春秋航空商店条目的开发者网站及[隐私链接](https://www.ch.com/privacy)均使用 `www.ch.com`；后者仅核对链接主机。
- 2026-12-28 匿名 GET [春秋航空公开官网](https://www.ch.com/) 返回 HTTP 200，无 Location，标题为“飞机票查询_国内国际打折特价机票预订||春秋航空官网”。官网根页显示春航官方 App 与客户端下载入口，印证此主机归属。另行匿名 GET 裸域 `ch.com` HTTPS 根页返回 HTTP 302 至 `www.ch.com`，只记录首跳；初始主机保持原路由，跳转请求按落地主机重新匹配。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`account.ch.com`、`ajax.springairlines.com`、`appmedia.springairlines.com`、`ask.ch.com`、`b2b.ch.com`、`castatic.fengkongcloud.cn`、`en.ch.com`、`flights.ch.com`、`gds-openapi.springairlines.com`、`help.ch.com`、`hk.ch.com`、`job.ch.com`、`jp.ch.com`、`kr.ch.com`、`media.springairlines.com`、`money.ch.com`、`news.ch.com`、`pages.ch.com`、`static.geetest.com`、`th.ch.com`、`trip.ch.com`。`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `ch.com` 首跳保持原路由，落地 www 后进入新组。同主机隐私政策、下载介绍和可能的票务路径也随组。另域账号、航班、客服、国际语言站、企业业务、静态素材及共享验证主机独立匹配。未查航班、登录、预约、订票、值机或支付。未下载客户端或实测原生流量，不保证业务可用。 同主机 `/privacy` 随组，另域登录状态检查框架及关联政策导航独立匹配。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [春秋航空官网](https://www.ch.com/)、[同主机隐私入口](https://www.ch.com/privacy)。首页和同主机 `/privacy` 页静态声明的 `LoginCheckerIframe` 指向 `passport.ch.com/Default/NoForceLogin`，与既有账号对照不同；隐私页另列 cms.ch.com、www.springtour.com 链接。未执行脚本、加载框架或检查登录状态。

新增排除对照（3 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`passport.ch.com`、`cms.ch.com`、`www.springtour.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`ch.com`、`account.ch.com`、`ajax.springairlines.com`、`appmedia.springairlines.com`、`ask.ch.com`、`b2b.ch.com`、`castatic.fengkongcloud.cn`、`en.ch.com`、`flights.ch.com`、`gds-openapi.springairlines.com`、`help.ch.com`、`hk.ch.com`、`job.ch.com`、`jp.ch.com`、`kr.ch.com`、`media.springairlines.com`、`money.ch.com`、`news.ch.com`、`pages.ch.com`、`static.geetest.com`、`th.ch.com`、`trip.ch.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.ch.com` website host is covered across all paths, not the entire native App. The bare host retains its route before the redirect lands on www. On-host privacy, download-information and possible ticketing paths are included. Separate account, flight, help, regional, business, media and shared verification hosts retain their routes. No flight search, sign-in, reservation, ticket purchase, check-in or payment was tested. No client download or native traffic was tested. The on-host `/privacy` page matches this group. The off-host login-status iframe and related policy links route separately. No script or iframe was run. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
