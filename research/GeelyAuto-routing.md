# 吉利汽车：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.geely.com` → `🚘 吉利汽车`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：吉利汽车](https://apps.apple.com/cn/app/id1518762715)：商店列出吉利汽车官方手机应用，开发者为浙江吉利控股集团有限公司，隐私入口另在 `geely-app-prod.oss-cn-hangzhou.aliyuncs.com`。
- 2026-12-28 匿名 GET [吉利汽车公开官网](https://www.geely.com/) 返回 HTTP 200，无 Location，标题为“GEELY吉利汽车-造每个人的智能精品车 -吉利汽车官方网站”。首页实际声明“下载吉利汽车APP”及 `app.geely.com` 的另域下载链接，印证品牌官网与 App 的关联；只核对静态声明，未打开下载链接。另行匿名 GET 裸域 `geely.com` HTTPS 根页返回 HTTP 301 至 `www.geely.com`，只记录首跳；初始主机保持原路由，跳转请求按落地主机重新匹配。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`app.geely.com`、`beian.miit.gov.cn`、`binyue.geely.com`、`boyue.geely.com`、`dh.geely.com`、`dm30webimages.geely.com`、`geely-h5.geely.com`、`haoyue.geely.com`、`icon.geely.com`、`job.geely.com`、`preface.geely.com`、`webapi.amap.com`、`weibo.com`、`www.beian.gov.cn`、`www.iautocloud.com.cn`、`xingyue.geely.com`、`xy.geely.com`、`zgh.com`。`geely-app-prod.oss-cn-hangzhou.aliyuncs.com` 来自商店开发者隐私声明；`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `geely.com` 首跳保持原路由，落地 www 后进入新组。同主机多车型、品牌与可能的购车入口均随组。另域车型站、集团、App 下载、招聘、隐私、素材及地图主机独立匹配。未试驾、登录、下单、支付或操作车辆。未下载客户端或实测原生流量，不保证业务可用。 官网服务页随组，另域认证二手车入口和统计配置主机独立匹配。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [吉利汽车服务页](https://www.geely.com/service)、[官网](https://www.geely.com/)。同主机 `/service` 的两处认证二手车链接均指向 cpo.geely.com；官网首页生产统计字段 `server_url` 声明 ubpdata.geely.com。未访问二手车业务或调用统计服务。

新增排除对照（2 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`cpo.geely.com`、`ubpdata.geely.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`geely.com`、`app.geely.com`、`beian.miit.gov.cn`、`binyue.geely.com`、`boyue.geely.com`、`dh.geely.com`、`dm30webimages.geely.com`、`geely-h5.geely.com`、`haoyue.geely.com`、`icon.geely.com`、`job.geely.com`、`preface.geely.com`、`www.beian.gov.cn`、`www.iautocloud.com.cn`、`xingyue.geely.com`、`xy.geely.com`、`zgh.com`、`geely-app-prod.oss-cn-hangzhou.aliyuncs.com`。
- `Amap → 🗺️ 高德地图`：`webapi.amap.com`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.geely.com` website host is covered across all paths, not the entire native App. The bare host retains its route before the redirect lands on www. On-host Geely model, brand and possible purchase pages are included. Separate model sites, group, App download, recruiting, privacy, asset and map hosts retain their routes. No test drive, sign-in, order, payment or vehicle controls were tested. No client download or native traffic was tested. The on-host service page matches this group. Certified used-car links and the declared analytics endpoint match separately. Neither service was accessed. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
