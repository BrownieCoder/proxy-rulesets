# 小鹏汽车：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.xiaopeng.com` → `🚗 小鹏汽车`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：小鹏汽车](https://apps.apple.com/cn/app/id1331318404)：小鹏汽车开发者为 Guangzhou Xiaopeng Motors Technology Co., Ltd.，商店的开发者隐私入口为 `events.xiaopeng.com`，并非本次目标。
- 2026-12-28 匿名 GET [小鹏汽车公开官网](https://www.xiaopeng.com/) 返回 HTTP 200，无 Location，标题为“小鹏汽车丨未来出行探索者”。官网明确展示“即刻下载小鹏 APP”和扫码下载，并在静态链接中声明与商店隐私入口相同的 `events.xiaopeng.com`，由此核实官网与 App 的公开关联。另行匿名 GET 裸域 `xiaopeng.com` HTTPS 根页返回 HTTP 301 至 `www.xiaopeng.com`，只记录首跳；初始主机保持原路由，跳转请求按落地主机重新匹配。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`bbs.xiaopeng.com`、`beian.miit.gov.cn`、`cn.aridge.com`、`events.xiaopeng.com`、`ir.xiaopeng.com`、`s.xiaopeng.com`、`security.xiaopeng.com`、`sip.xiaopeng.com`、`store.xiaopeng.com`、`vd.xiaopeng.com`、`weibo.com`、`www.beian.gov.cn`、`xiaopeng.jobs.feishu.cn`、`xps01.xiaopeng.com`。`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `xiaopeng.com` 首跳保持原路由，落地 www 后进入新组。同主机其他车型以及预约路径也随组；另域社区、商城、投资者、活动与商店隐私入口、素材和招聘保持原路由。未预约试驾、选购、登录、充电、支付或操作车辆。未下载客户端或实测原生流量，不保证业务可用。 试驾链接 `https://xiaopeng.com/appointment.html` 初始请求仍走 ChinaMax；301 跳至 `https://www.xiaopeng.com/appointment.html` 后才进入小鹏组。隐私页另域图片 xps11.xiaopeng.com 独立选路。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [小鹏汽车官网](https://www.xiaopeng.com/)、[预约首跳](https://xiaopeng.com/appointment.html)。首页预约试驾链接指向裸域的 `/appointment.html`，匿名首跳 HTTP 301，另行读取 [www 预约介绍页](https://www.xiaopeng.com/appointment.html) 返回 HTTP 200。评审给出的另域隐私页本次返回 404；改从[中国区商店](https://apps.apple.com/cn/app/id1331318404)核对当前[开发者隐私政策](https://events.xiaopeng.com/gd8nk0.html)，HTTP 200，静态 `img[src]` 声明 xps11.xiaopeng.com，与原列的另一图片主机不同。未执行脚本、加载图片或提交预约。

新增排除对照（1 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`xps11.xiaopeng.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`xiaopeng.com`、`bbs.xiaopeng.com`、`beian.miit.gov.cn`、`cn.aridge.com`、`events.xiaopeng.com`、`ir.xiaopeng.com`、`s.xiaopeng.com`、`security.xiaopeng.com`、`sip.xiaopeng.com`、`store.xiaopeng.com`、`vd.xiaopeng.com`、`www.beian.gov.cn`、`xiaopeng.jobs.feishu.cn`、`xps01.xiaopeng.com`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.xiaopeng.com` website host is covered across all paths, not the entire native App. The bare host retains its route before the redirect lands on www. The XPENG website includes on-host vehicle pages, App information and appointment paths. Separate community, shop, investor, campaign/privacy, asset and recruiting hosts keep their existing routes. Test drives, orders, sign-in, charging, payment and vehicle controls were not tested. No client download or native traffic was tested. The appointment link starts at `https://xiaopeng.com/appointment.html` on ChinaMax. The 301 destination `https://www.xiaopeng.com/appointment.html` enters the XPeng group. The policy image host xps11.xiaopeng.com routes independently. No booking was submitted or image fetched. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
