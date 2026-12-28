# 四川航空：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.sichuanair.com` → `✈️ 四川航空`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：四川航空](https://apps.apple.com/cn/app/id1396362214)：商店条目为四川航空官方应用，开发者网站指向 `www.sichuanair.com`，隐私入口另在 `m.sichuanair.com`。
- 2026-12-28 匿名 GET [四川航空公开官网](https://www.sichuanair.com/) 返回 HTTP 200，无 Location，标题为“四川航空股份有限公司官方网站-飞机票查询预订_航班查询_最新打折特价机票_川航网上值机”。公开首页展示川航手机客户端、扫码下载介绍，与商店所列的开发者网站一致。裸域 `sichuanair.com` 本次 HTTPS 检查未取得 HTTP 响应，不推断是否跳转，仅作为根域隔离对照。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`app.gpticket.org`、`beian.miit.gov.cn`、`bid.sichuanair.com`、`flights.sichuanair.com`、`news.sichuanair.com`、`s.sichuanair.com`、`salg-sichuanair.com`、`serviceapp.sichuanair.com`、`shop40741053.m.youzan.com`、`vip.sichuanair.com`、`weibo.com`、`www.beian.gov.cn`、`zhaopin.sichuanair.com`。`m.sichuanair.com` 来自商店开发者隐私声明；`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `sichuanair.com` 保持独立匹配，未确认跳转。同主机所有语言、机票、值机及政策介绍路径随组；另域移动隐私、会员、航班、服务、招聘、招标与第三方链接独立匹配。未查航班、登录、订票、值机、支付或提交表单。未下载客户端或实测原生流量，不保证业务可用。 `www.sichuanair.com/about-privacy.html` 属于同主机范围；海外官网及另域风控声明各自选路。既有会员主机仍独立匹配。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [四川航空公开政策](https://www.sichuanair.com/about-privacy.html)、[四川航空官网](https://www.sichuanair.com/)。[川航公开政策 PDF，第 1 页](https://www.sichuanair.com/3utcms/webfile/pdf/202604.pdf#page=1) 在适用范围中明确写出海外官网 global.sichuanair.com。另核对官网政策入口，本次静态 HTML 未直接定位该域名；以独立可读的政策原文为据。官网首页风控配置声明 rcs.sichuanair.com，未请求相关服务。

新增排除对照（2 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`global.sichuanair.com`、`rcs.sichuanair.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`sichuanair.com`、`app.gpticket.org`、`beian.miit.gov.cn`、`bid.sichuanair.com`、`flights.sichuanair.com`、`news.sichuanair.com`、`s.sichuanair.com`、`salg-sichuanair.com`、`serviceapp.sichuanair.com`、`shop40741053.m.youzan.com`、`vip.sichuanair.com`、`www.beian.gov.cn`、`zhaopin.sichuanair.com`、`m.sichuanair.com`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.sichuanair.com` website host is covered across all paths, not the entire native App. The bare host retains its route; no redirect was confirmed. All paths on the Sichuan Airlines website, including locale, ticket, check-in and policy pages, follow the group. Separate mobile privacy, loyalty, flight, service, recruiting, tender and third-party hosts retain their routes. Flight searches, sign-in, booking, check-in, payment and form submission were not tested. No client download or native traffic was tested. The on-host `/about-privacy.html` entry matches this group. The overseas website listed in the official policy document, separate risk-control declaration and loyalty site retain their routes. No risk check or airline transaction was performed. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
