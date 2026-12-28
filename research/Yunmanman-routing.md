# 运满满货主：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.ymm56.com` → `🚚 运满满货主`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：运满满货主](https://apps.apple.com/cn/app/id959527368)：商店列出运满满货主 App，隐私政策入口在 `static.56qq.com`，不把该另域并入官网主机。
- 2026-12-28 匿名 GET [运满满货主公开官网](https://www.ymm56.com/) 返回 HTTP 200，无 Location，标题为“运满满官网_找车拉货物流货运平台”。运满满官网首页明确列出“货主版下载”和“司机版下载”；结合货主版商店条目确认同品牌公开入口，但不能按主机区分货主版、司机版及平台其他产品。另行匿名 GET 裸域 `ymm56.com` HTTPS 根页返回 HTTP 301 至 `www.ymm56.com`，只记录首跳；初始主机保持原路由，跳转请求按落地主机重新匹配。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`beian.miit.gov.cn`、`imagecdn.ymm56.com`、`jobs.fulltruckalliance.com`、`m.ymm56.com`、`qiye.ymm56.com`、`static.ymm56.com`、`www.12377.cn`、`www.beian.gov.cn`、`www.fulltruckalliance.com`、`www.ymm-ccl.com`。`static.56qq.com` 来自商店开发者隐私声明；`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `ymm56.com` 首跳保持原路由，落地 www 后进入新组。官网并非仅供货主，司机版等同主机路径也随组。另域移动、企业服务、集团、招聘、静态资源与隐私政策独立匹配。未找车、发布货源、查询订单、登录或支付。未下载客户端或实测原生流量，不保证业务可用。 同主机媒体页随组；百度外链、好看视频和腾讯视频分别保持 ChinaMax、好看视频和腾讯视频策略。另域素材与预取提示不由本组接管。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [运满满媒体印象](https://www.ymm56.com/impression.html)、[商店所列隐私入口](https://static.56qq.com/microweb/)。同主机媒体印象页的链接含 mbd.baidu.com、haokan.baidu.com、v.qq.com。商店政策入口的公开页面声明了 image.ymm56.com、ymm.oss-cn-hangzhou.aliyuncs.com 的 DNS 预取提示，内联文字还列出 maliang.ymm56.com。未执行页面或加载媒体；预取声明不证明发生请求。

新增排除对照（6 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`mbd.baidu.com`、`image.ymm56.com`、`ymm.oss-cn-hangzhou.aliyuncs.com`、`maliang.ymm56.com`。
- `HaokanVideo → 🎬 好看视频`：`haokan.baidu.com`。
- `TencentVideo → 📺 腾讯视频`：`v.qq.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`ymm56.com`、`beian.miit.gov.cn`、`imagecdn.ymm56.com`、`jobs.fulltruckalliance.com`、`m.ymm56.com`、`qiye.ymm56.com`、`static.ymm56.com`、`www.12377.cn`、`www.beian.gov.cn`、`www.fulltruckalliance.com`、`static.56qq.com`。
- `MATCH → 🧭 Final`：`www.ymm-ccl.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.ymm56.com` website host is covered across all paths, not the entire native App. The bare host retains its route before the redirect lands on www. The Yunmanman website introduces both shipper and driver editions; it is not shipper-exclusive. Separate mobile, enterprise, group, recruiting, asset and privacy hosts retain their routes. No vehicle search, freight listing, order lookup, sign-in or payment was tested. No client download or native traffic was tested. The on-host press page matches this group. Baidu, Haokan Video and Tencent Video links retain ChinaMax, HaokanVideo and TencentVideo respectively; off-host resource declarations are separate. Prefetch hints do not prove a request was made. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
