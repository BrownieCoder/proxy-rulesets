# 首旅如家：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.bthhotels.com` → `🏨 首旅如家`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：首旅如家](https://apps.apple.com/cn/app/id435921465)：商店列出首旅如家，开发者为如家酒店连锁，开发者隐私入口在 `app.homeinns.com`，与官网主机不同。
- 2026-12-28 匿名 GET [首旅如家公开官网](https://www.bthhotels.com/) 返回 HTTP 200，无 Location，标题为“首旅酒店集团官网-建国、京伦、和颐、莫泰等子品牌酒店预订”。首页明确列出首旅如家与 App 下载介绍，标题同时提及建国、京伦、和颐、莫泰等酒店品牌，结合商店条目核实为集团公开入口，而非 App 专属网络端点。另行匿名 GET 裸域 `bthhotels.com` HTTPS 根页返回 HTTP 301 至 `www.bthhotels.com`，只记录首跳；初始主机保持原路由，跳转请求按落地主机重新匹配。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`activity.bthhotels.com`、`api.map.baidu.com`、`beian.miit.gov.cn`、`eps.bthhotels.com`、`ir.bthhotels.com`、`login2.bthhotels.com`、`s22.cnzz.com`、`sl-xcx-front.homeinns.com`、`webapi.amap.com`、`webimgs.bthhotels.com`、`www.beian.gov.cn`。`app.homeinns.com` 来自商店开发者隐私声明；`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `bthhotels.com` 首跳保持原路由，落地 www 后进入新组。集团同主机各酒店品牌均会随组；另域账号、活动、投资者、移动站、政策、地图和资源主机独立匹配。未查询房态、登录、预订或支付。未下载客户端或实测原生流量，不保证业务可用。 官网默认直连不覆盖另域统计资源：www.google-analytics.com 与 hm.baidu.com 仍先由 Privacy 拒绝。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [首旅如家官网](https://www.bthhotels.com/)。首页内联脚本分别声明 `www.google-analytics.com/analytics.js` 与 `hm.baidu.com/hm.js`，未执行或加载统计脚本。

新增排除对照（2 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `Privacy → REJECT`：`www.google-analytics.com`、`hm.baidu.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`bthhotels.com`、`activity.bthhotels.com`、`beian.miit.gov.cn`、`eps.bthhotels.com`、`ir.bthhotels.com`、`login2.bthhotels.com`、`sl-xcx-front.homeinns.com`、`webimgs.bthhotels.com`、`www.beian.gov.cn`、`app.homeinns.com`。
- `BaiduMap → 🗺️ 百度地图`：`api.map.baidu.com`。
- `MATCH → 🧭 Final`：`s22.cnzz.com`。
- `Amap → 🗺️ 高德地图`：`webapi.amap.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.bthhotels.com` website host is covered across all paths, not the entire native App. The bare host retains its route before the redirect lands on www. This is the multi-brand hotel group site, including its App promotion and all on-host hotel brands. Separate account, promotion, investor, mobile, policy, map and asset hosts retain their routes. No room availability, sign-in, booking or payment was tested. No client download or native traffic was tested. DIRECT applies only to the site; Privacy still rejects both analytics hosts before this group. Static script declarations only; no scripts were run or fetched. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
