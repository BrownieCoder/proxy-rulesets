# 网易云课堂：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,study.163.com` → `🎓 网易云课堂`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id880452926)：网易云课堂。商店开发者网站为 `study.163.com`，隐私链接也在该主机。[网易云课堂官网](https://study.163.com/) 匿名 GET HTTP 200、无 Location，标题为网易云课堂，正文含扫码下载官方 App，静态商店链接 id880452926 与该条目相同。共享裸域 `https://163.com/` 首跳 301 至 `www.163.com`，均不纳入。
- 官网静态标签列有 `mooc.study.163.com`、`ai.youdao.com`、`edu-cms.nosdn.127.net`、`edu-image.nosdn.127.net`、`icon.nosdn.127.net`、`s2.stu.126.net`、`mc.stu.126.net`、`itunes.apple.com`、`weibo.com`、`www.icourse163.org`；HTML 另声明 `chat.study.163.com`、`s.stu.126.net`。`open.163.com`、`music.163.com`、`you.163.com` 为共享根下其他产品隔离对照，并非声称页面依赖。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`study.163.com` 的全部路径随组，包括同主机隐私、课程和可能存在的账户、学习、订单入口。另域 MOOC、聊天、资源、有道与网易公开课分别匹配；`www.icourse163.org`、`music.163.com`、`you.163.com`、`itunes.apple.com`、`weibo.com` 仍分别走中国大学 MOOC、网易云音乐、网易严选、Apple 和微博。未登录、选课、播放、支付、下载或实测原生流量。 独立课程、注册和链接推送主机不随组；HTTPS 推送声明 zz.bdstatic.com 仍被 Privacy 拒绝。`open.163.com` 在本 PR 单独验证时走 ChinaMax，若同时启用 #197 则走网易公开课组，不由云课堂接管。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [网易云课堂](https://study.163.com/)。首页课程前缀 `v2Prefix` 与注册配置分别声明 course.study.163.com、zc.reg.163.com。链接提交代码的 HTTPS 分支指向 zz.bdstatic.com，另一分支指向 push.zhanzhang.baidu.com。未执行登录脚本、加载资源或发起推送。

新增排除对照（4 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`course.study.163.com`、`zc.reg.163.com`、`push.zhanzhang.baidu.com`。
- `Privacy → REJECT`：`zz.bdstatic.com`。

交叉核验（无合并）：`open.163.com` → #197 `🎥 网易公开课`。仅在对应精确策略同时存在时才进入该组。当前排除断言只要求不进入本组，后续集成应以当时的 main 为准。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`163.com`、`www.163.com`、`mooc.study.163.com`、`chat.study.163.com`、`ai.youdao.com`、`edu-cms.nosdn.127.net`、`edu-image.nosdn.127.net`、`icon.nosdn.127.net`、`s2.stu.126.net`、`s.stu.126.net`、`mc.stu.126.net`、`open.163.com`。
- `Apple → 🍎 Apple`：`itunes.apple.com`、`apps.apple.com`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `ChinaUniversityMOOC → 🎓 中国大学 MOOC`：`www.icourse163.org`。
- `NetEaseMusic → 🎵 网易云音乐`：`music.163.com`。
- `NetEaseYanxuan → 🛍️ 网易严选`：`you.163.com`。

本次对照还包括 `open.163.com`。若同时启用这些服务各自的精确策略，请求可先命中对应服务组，仍不由本组接管。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `study.163.com` match, including policy, course and possible account, study and order pages. Separate MOOC, chat, asset, Youdao and Open Courses hosts remain outside this rule; China University MOOC, NetEase Music, Yanxuan, Apple and Weibo retain their groups. No sign-in, course selection, playback, payment, downloads or native traffic tested. Separate course, registration and link-submission hosts match independently; Privacy rejects the HTTPS branch zz.bdstatic.com. `open.163.com` retains ChinaMax in this PR alone and matches NetEase Open Courses when #197 is enabled, never this group. No sign-in, download or link submission was performed. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. When installed alongside other service policies, the excluded hosts may use their own groups, never this one. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
