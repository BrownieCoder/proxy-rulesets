# 海南航空：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.hnair.com` → `✈️ 海南航空`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：海南航空](https://apps.apple.com/cn/app/id465617429)：中国区应用为海南航空；开发者网站指向 `www.hnair.com`，隐私入口在 `m.hnair.com`，商店介绍还列出多家集团航司。
- 2026-12-28 匿名 GET [海南航空公开官网](https://www.hnair.com/) 返回 HTTP 200，无 Location，标题为“海南航空官网_机票查询_航班查询_特价机票_网上值机”。首页明确展示“海南航空APP”和客户端介绍，与商店开发者网站相互印证。裸域 `hnair.com` 本次 HTTPS 检查未取得 HTTP 响应，不推断是否跳转，仅作为根域隔离对照。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`ccgn.hnair.com`、`csp.hnair.com`、`dkh.hnair.com`、`espb2b.hnair.com`、`ffp.hnair.com`、`gt.hnair.com`、`im.hnair.com`、`m.hnair.com`、`new.hnair.com`、`recruitment.hnair.com`、`trip.hnair.com`、`www.hainanairlines.com`、`www.hnacargo.com`、`www.hongkongairlines.com`、`www.tianjin-air.com`、`wza.hnair.com`、`zzgq.hnair.com`。`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `hnair.com` 保持独立匹配，未确认跳转。同主机的机票、值机与其他航司相关介绍也随组；其他航司的官网、另域移动版、会员、旅行、客服、货运及招聘等入口独立匹配。未查航班、登录、订票、值机或支付。未下载客户端或实测原生流量，不保证业务可用。 官网内的搜索入口随组，另域表单提交、积分商城及其他航司链接独立选路。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [海南航空官网](https://www.hnair.com/)。首页搜索表单的 `action` 指向 search.hnair.com，积分商城链接指向 www.wepoints.com.cn；航司导航还列出 www.jdair.net、www.luckyair.net、www.westair.cn 和 www.fuzhou-air.cn。仅查看表单与链接，未提交搜索或进入商城、购票。

新增排除对照（6 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`search.hnair.com`、`www.wepoints.com.cn`、`www.jdair.net`、`www.luckyair.net`、`www.westair.cn`、`www.fuzhou-air.cn`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`hnair.com`、`ccgn.hnair.com`、`csp.hnair.com`、`dkh.hnair.com`、`espb2b.hnair.com`、`ffp.hnair.com`、`gt.hnair.com`、`im.hnair.com`、`m.hnair.com`、`new.hnair.com`、`recruitment.hnair.com`、`trip.hnair.com`、`www.hainanairlines.com`、`www.hnacargo.com`、`www.hongkongairlines.com`、`www.tianjin-air.com`、`wza.hnair.com`、`zzgq.hnair.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.hnair.com` website host is covered across all paths, not the entire native App. The bare host retains its route; no redirect was confirmed. The Hainan Airlines web host includes on-host flight, check-in and group-carrier content. Other airlines’ websites and separate mobile, loyalty, travel, service, cargo and recruitment hosts retain their routes. Flight search, sign-in, booking, check-in and payment were not tested. No client download or native traffic was tested. The on-site search entry matches this group. Its off-host form destination, loyalty store and other airlines’ links retain their own routes. No form submission, redemption or booking was tested. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
