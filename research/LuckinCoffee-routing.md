# 瑞幸咖啡：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.lkcoffee.com` → `☕ 瑞幸咖啡`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：瑞幸咖啡](https://apps.apple.com/cn/app/id1296749505)：商店开发者为 Beijing Luckin Coffee Co., Ltd，开发者隐私链接声明 `m.lkcoffee.com`，不扩至移动主机。
- 2026-12-28 匿名 GET [瑞幸咖啡公开官网](https://www.lkcoffee.com/) 返回 HTTP 200，无 Location，标题为“瑞幸咖啡”。中文官网明确列出瑞幸咖啡 App、下载提示与另一个合作伙伴 App，公开信息与商店条目对应；不能将集团多产品网站视为原生点单接口。另行匿名 GET 裸域 `lkcoffee.com` HTTPS 根页同样 HTTP 200、无 Location，标题为“瑞幸咖啡”；不把裸域扩大为正向规则。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`beian.miit.gov.cn`、`corp.lkcoffee.com`、`investor.lkcoffee.com`、`s2.luckincoffeecdn.com`、`unpkg.luckincoffeecdn.com`、`www.beian.gov.cn`。`m.lkcoffee.com` 来自商店开发者隐私声明；`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。`lkcoffee.com` HTTPS 根页独立返回 200、无跳转，保持原路由。同主机加盟、合作伙伴及不同语言介绍随组；另域移动隐私、企业、投资者与 CDN 保持独立匹配。未登录、浏览门店、下单、支付或提交加盟资料。未下载客户端或实测原生流量，不保证业务可用。 `m.lkcoffee.com/` 首跳走 ChinaMax，302 落地 `www.lkcoffee.com/` 才进入瑞幸组；同一移动主机的 `/appClient/helpCenter/privacyAgreement` 直接返回 200，仍走 ChinaMax。另域脚本独立选路，hm.baidu.com 仍被 Privacy 拒绝。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [移动首页](https://m.lkcoffee.com/)、[商店所列隐私页](https://m.lkcoffee.com/appClient/helpCenter/privacyAgreement)。匿名 HTTPS GET 移动根页返回 302，指向 [www 首页](https://www.lkcoffee.com/)；另行访问落地页返回 200。同一移动主机的 `/appClient/helpCenter/privacyAgreement` 返回 200、无 Location。政策页的脚本声明涉及 wap.luckincoffeecdn.com、res.wx.qq.com，DNS 预取提示含 hm.baidu.com；未执行脚本或请求这些资源。

新增排除对照（3 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`wap.luckincoffeecdn.com`、`res.wx.qq.com`。
- `Privacy → REJECT`：`hm.baidu.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`lkcoffee.com`、`beian.miit.gov.cn`、`corp.lkcoffee.com`、`investor.lkcoffee.com`、`s2.luckincoffeecdn.com`、`unpkg.luckincoffeecdn.com`、`www.beian.gov.cn`、`m.lkcoffee.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.lkcoffee.com` website host is covered across all paths, not the entire native App. The separate bare HTTPS host returned 200 without a redirect and retains its route. The Chinese Luckin Coffee website also includes on-host franchise, partner and other locale content. Separate mobile privacy, corporate, investor and CDN hosts retain their routes. No sign-in, store lookup, order, payment or franchise application was attempted. No client download or native traffic was tested. `m.lkcoffee.com/` first matches ChinaMax and returns 302 to `www.lkcoffee.com/`, which enters Luckin Coffee. On that same mobile host, `/appClient/helpCenter/privacyAgreement` returned 200 without redirect and stays on ChinaMax. Separate scripts retain their routes and Privacy still rejects hm.baidu.com. No scripts were executed. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
