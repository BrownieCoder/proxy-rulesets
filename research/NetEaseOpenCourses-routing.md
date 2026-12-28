# 网易公开课：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,open.163.com` → `🎥 网易公开课`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id415424368)：网易公开课。商店开发者网站为 `http://open.163.com`，独立 HTTP GET 200、无跳转；隐私入口另指 `gb.corp.163.com`，本次匿名 HTTP 连接中断，未确认政策正文。[网易公开课官网](https://open.163.com/) 匿名 GET HTTP 200、无 Location，标题及正文明确网易公开课，含客户端下载及扫码下载提示。共享根 `https://163.com/` 首跳 HTTP 301 至 `www.163.com`，未将二者纳入。
- 官网静态标签列出 `c.open.163.com`、`s2.open.163.com`、`vip.open.163.com`、`ugc.open.163.com`、`open-image.ws.126.net`、`static.ws.126.net`、`v.163.com`、`yuedu.163.com`、`cidian.youdao.com`、`fanyi.youdao.com`、`www.xuetangx.com`、`www.zhihu.com`；HTML 另声明 `m.open.163.com`、`so.open.163.com`。另将 `study.163.com`、`music.163.com`、`you.163.com` 作为网易共享根下其他产品隔离对照，并非声称页面依赖。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`open.163.com` 全部路径随组，包括同主机多类课程、公开介绍和可能存在的账号或直播入口。另域隐私、移动版、会员、搜索、资源、网易云课堂和外部教育站各按原规则匹配，`music.163.com`、`you.163.com`、`www.zhihu.com` 保持网易云音乐、网易严选、知乎。未登录、播放、报名、付费、下载或实测原生流量。 另域注册、账号组件和图片各自选路。`study.163.com`、`www.xuetangx.com` 在本 PR 单独验证时走 ChinaMax；同时启用 #198、#199 时分别进入网易云课堂、学堂在线组，仍不由公开课组接管。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [网易公开课](https://open.163.com/)。官网注册配置 `regUrlForce` 指向 zc.reg.163.com，账号初始化分支和样式中的背景图分别列出 urswebzj.nosdn.127.net、cms-bucket.ws.126.net。仅核验静态 HTML，未执行登录脚本或加载图片。

新增排除对照（3 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`zc.reg.163.com`、`urswebzj.nosdn.127.net`、`cms-bucket.ws.126.net`。

交叉核验（无合并）：`www.xuetangx.com` → #199 `🏫 学堂在线`；`study.163.com` → #198 `🎓 网易云课堂`。仅在对应精确策略同时存在时才进入该组。当前排除断言只要求不进入本组，后续集成应以当时的 main 为准。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`163.com`、`www.163.com`、`gb.corp.163.com`、`c.open.163.com`、`s2.open.163.com`、`vip.open.163.com`、`ugc.open.163.com`、`open-image.ws.126.net`、`static.ws.126.net`、`m.open.163.com`、`so.open.163.com`、`v.163.com`、`yuedu.163.com`、`cidian.youdao.com`、`fanyi.youdao.com`、`www.xuetangx.com`、`study.163.com`。
- `Zhihu → 💡 知乎`：`www.zhihu.com`。
- `NetEaseMusic → 🎵 网易云音乐`：`music.163.com`。
- `NetEaseYanxuan → 🛍️ 网易严选`：`you.163.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

本次对照还包括 `www.xuetangx.com`、`study.163.com`。若同时启用这些服务各自的精确策略，请求可先命中对应服务组，仍不由本组接管。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `open.163.com` match, including public courses and possible account or live pages. Separate privacy, mobile, membership, search, media assets, Cloud Classroom and external education hosts remain outside this rule. NetEase Music, Yanxuan and Zhihu retain their groups. No sign-in, playback, enrollment, payment, downloads or native traffic tested. Off-host registration, account components and artwork route separately. `study.163.com` and `www.xuetangx.com` retain ChinaMax in this PR alone and use NetEase Cloud Classroom and XuetangX, respectively, when #198 and #199 are also enabled. Neither is part of Open Courses; no sign-in script ran. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. When installed alongside other service policies, the excluded hosts may use their own groups, never this one. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
