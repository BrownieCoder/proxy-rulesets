# 理想汽车：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.lixiang.com` → `🚙 理想汽车`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：理想汽车](https://apps.apple.com/cn/app/id1370245656)：理想汽车的商店开发者网站及[开发者隐私入口](https://www.lixiang.com/agreement/privacy.html)均以 `www.lixiang.com` 为主机；后者仅核对链接。
- 2026-12-28 匿名 GET [理想汽车公开官网](https://www.lixiang.com/) 返回 HTTP 200，无 Location，标题为“理想汽车 移动的家”。页面明确展示“扫码下载理想汽车App”，与商店开发者网站一致。另行匿名 GET 裸域 `lixiang.com` HTTPS 根页返回 HTTP 301 至 `www.lixiang.com`，只记录首跳；初始主机保持原路由，跳转请求按落地主机重新匹配。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`beian.miit.gov.cn`、`ir.lixiang.com`、`p.ampmake.com`、`s.ampmake.com`、`weibo.com`、`www.beian.gov.cn`。`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `lixiang.com` 首跳保持原路由，落地 www 后进入新组。同主机车型、隐私政策及可能存在的预约路径也随组。另域投资者、素材、微博与备案入口独立匹配；未下单、登录、预约、支付、充电或控制车辆。未下载客户端或实测原生流量，不保证业务可用。 同主机官网与隐私协议随组，另域接口和直播状态资源分别选路。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [理想汽车官网](https://www.lixiang.com/)、[官方隐私入口](https://www.lixiang.com/agreement/privacy.html)。首页和同主机 `/agreement/privacy.html` 的生产 `apiPrefix` 声明 api-web.lixiang.com；首页的 CDN 与直播状态配置另列 live-status.ampmake.com。仅核对静态字段，未调用接口或播放直播。

新增排除对照（2 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`api-web.lixiang.com`、`live-status.ampmake.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`lixiang.com`、`beian.miit.gov.cn`、`ir.lixiang.com`、`p.ampmake.com`、`s.ampmake.com`、`www.beian.gov.cn`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.lixiang.com` website host is covered across all paths, not the entire native App. The bare host retains its route before the redirect lands on www. The Li Auto site includes all on-host model, privacy and possible appointment pages. Separate investor, asset, Weibo and registration hosts keep their routes. No order, sign-in, appointment, payment, charging or vehicle controls were tested. No client download or native traffic was tested. The site and its on-host privacy agreement match this group. Separate API and live-status hosts retain their routes. Only static configuration was checked; no API or stream was used. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
