# 迅雷：公开入口分流依据

基线：`27c9860b02f346f9e96323c42062275dbf085ae2`。新增 `DOMAIN,www.xunlei.com`，对应 `⚡ 迅雷` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [迅雷官网](https://www.xunlei.com/)：匿名读取同主机 HTTP 200；公开页面列出迅雷客户端及 Android、iOS 入口，也声明另域 `mobile.xunlei.com`、`xlpan.xunlei.com`、`down.sandai.net` 和 `hm.baidu.com`。仅核对页面及链接，未打开安装包或加载另域资源。
- [中国区 App Store](https://apps.apple.com/cn/app/id1503466530)：确认迅雷 App 及官网所列运营主体；商店隐私政策链接使用另域 `i.xunlei.com`，不是官网主机。
- 迅雷官网产品菜单将 Mac、NAS、TV 版分别链接到 `mac.xunlei.com`、`nas.xunlei.com`、`tv.xunlei.com`；迅雷影音的 Windows 安装链接使用 `xmp.down.sandai.net`，不同于其 Mac 版链接的 `down.sandai.net`。只核对公开链接，未下载。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，包括同主机的产品、公司和新闻介绍。另域客户端（含 Mac、NAS、TV 版）、会员、隐私、网盘、影音、游戏和安装包（含 `xmp.down.sandai.net`）不随组，已有安全拦截保持不变。未下载安装、登录、传输文件、打开分享、播放或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`xunlei.com`、`mobile.xunlei.com`、`pc.xunlei.com`、`vip.xunlei.com`、`i.xunlei.com`、`xlpan.xunlei.com`、`video.xunlei.com`、`youxi.xunlei.com`、`open.xunlei.com`、`open.thunderurl.com`、`down.sandai.net`、`mac.xunlei.com`、`nas.xunlei.com`、`tv.xunlei.com`、`xmp.down.sandai.net`、`hm.baidu.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public website host `www.xunlei.com` is covered, including its on-host product, company and news pages. Separate client, membership, privacy, cloud drive, media, gaming and installer hosts retain their routes, as do existing security blocks. The Mac, NAS and TV links use separate hosts (`mac.xunlei.com`, `nas.xunlei.com`, `tv.xunlei.com`), and the Windows media installer uses `xmp.down.sandai.net`, distinct from `down.sandai.net`. Installation, sign-in, file transfers, shares, playback and native-app traffic were not tested.
