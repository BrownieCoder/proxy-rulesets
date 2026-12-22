# 中国东方航空：公开入口分流依据

基线：`a23fe4450213c21836824f1e606c873b29111b17`。新增 `DOMAIN,www.ceair.com` → `✈️ 中国东方航空`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id419275564)：东方航空，开发者 China Eastern Airlines Co.,LTD.；商店开发者网站实际指向 `www.ceair.com`；[商店隐私入口](https://ecactivity.ceair.com/UI/ADDSRE1166/app/details.html?id=217) 匿名 GET HTTP 200、标题为公告讯息，未获得可读政策正文。
- [东航官方可读隐私政策](https://global.ceair.com/global/static/ceairRules/LegalAndPrivacyTerms/) 匿名 GET HTTP 200，正文明确将 `www.ceair.com` 与东方航空 App 列为适用平台，构成官方归属依据。
- [官网根地址](https://www.ceair.com/) 于 2026-12-22 匿名 GET HTTP 200、无 Location、无标题，返回保护壳，仅声明 `blocksrc.haplat.net` 保护脚本；未执行或绕过，不将其视为业务主页成功加载。`https://ceair.com/` 返回 HTTP 301 至 https www；HTTP 裸域返回 301 至 HTTP www，只记录首跳。
- [官网 Cookie 政策](https://activity.ceair.com/UI/19625cookies/pc/index_en.html) 网页工具可读，独立 GET 因旧 TLS 失败，未绕过；该政策与[东方万里行公开简介](https://easternmiles.ceair.com/member/huiyuanshouce/app/hysc/wlxjj.html) 声明移动官网 `m.ceair.com`，会员介绍页匿名 GET HTTP 200 并声明 `g.alicdn.com`、`o.alicdn.com` 脚本资源；未执行脚本或访问会员功能。

- 2026-12-22 [另一官方自助入口](https://i.ceair.com/) 的公开索引列出自助服务与账户管理；独立匿名 GET HTTP 200、无跳转，但仅静态壳，无可验证业务正文，实际资源标签声明 `ecresource.ceair.com` 和 `webapi.amap.com`。未请求或执行资源。 [东航官方机场指南](https://global.ceair.com/global/static/Announcement/TravelTips/airportguide/airportinfo/N_Ariport/) 匿名 HTTP 200，在正文中明确声明移动 E 值机域名 `b2m.ceair.com`（非实际链接或访问实测）。[2025-07-28 官方直销渠道公告](https://globalgt.ceair.com/global/static/Announcement/AnnouncementMessage/notices/202507/t20250728_28652.html) 匿名 HTTP 200，公开正文说明官网、官方 App/小程序等渠道；不推断这些渠道整体被覆盖。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官方精确主机全部路径随组，包括可能存在的语言、币种、账户或航空业务入口；本次匿名官网仅返回保护页面，未确认业务主页可用。裸域 `ceair.com` 初始请求保持原路由，www 落地进入新组；另域隐私、Cookie、全球站、手机站、东方万里行会员、自助/账户、移动值机声明入口、公开公告、共享 CDN、地图与保护脚本主机独立匹配，`webapi.amap.com` 仍走高德地图。仅确认公开声明及另域静态壳，未加载或执行资源、未绕过保护脚本，未登录、查航班、订票、值机、支付、下载或实测原生流量，不保证航司业务或地区功能可用。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`ceair.com`、`ecactivity.ceair.com`、`global.ceair.com`、`activity.ceair.com`、`m.ceair.com`、`easternmiles.ceair.com`、`g.alicdn.com`、`o.alicdn.com`、`blocksrc.haplat.net`、`i.ceair.com`、`ecresource.ceair.com`、`webapi.amap.com`、`b2m.ceair.com`、`globalgt.ceair.com`。`ceair.com` 为已实测裸域跳转首跳；商店、官方政策、Cookie 与会员介绍形成上述另域公开证据；`g.alicdn.com`、`o.alicdn.com` 和 `blocksrc.haplat.net` 为静态声明，未请求/执行资源。新增自助入口及静态资源、地图源来自公开索引及壳页静态标签，移动值机域仅有官网指南正文声明，公告域来自可读公开公告。`webapi.amap.com` 保持高德地图，其余四域保持 ChinaMax。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only the official `www.ceair.com` entry host is covered, across all paths and locales. An anonymous root request returned a protection shell, not a confirmed operational homepage; no protection script was executed or bypassed. The bare host retains its route before redirecting to www. Separate privacy, international, mobile, activity, loyalty, self-service/account, announced mobile check-in, public-announcement, shared asset/protection and map hosts retain their routes; `webapi.amap.com` remains Amap. Only public declarations and a static shell were inspected; resources were not loaded or executed. Sign-in, flight searches, booking, check-in, payment, downloads and native traffic were not tested.
