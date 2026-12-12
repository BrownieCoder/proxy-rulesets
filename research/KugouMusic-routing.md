# 酷狗音乐：公开入口分流依据

基线：`5e3a67b6bb6c3774b4ca15ab174f11c1b0a8f361`。新增 `DOMAIN,www.kugou.com` → `🎵 酷狗音乐`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id472208016)：本条目为酷狗音乐手机端。开发者网站使用 `download.kugou.com`，商店所列隐私入口使用 `m.kugou.com`，都不随官网组。
- [酷狗音乐官网](https://www.kugou.com/)：匿名请求 HTTP 200。公开导航可见独立下载、VIP、直播、音乐人服务和其他音乐平台链接；官网页脚的隐私与服务协议链接在 `activity.kugou.com`。只核对 HTML 和公开导航，未操作播放器或打开下载链接。
- [酷狗官网隐私入口](https://www.kugou.com/about/privacy.html)：该 `www` 起始请求返回 HTTP 302 到 `activity.kugou.com`；跳转落地 HTTP 200。前后两段按各自的主机匹配，政策正文不随酷狗组。

- [酷狗音乐首页](https://www.kugou.com/)的公开 HTML 在封面属性中声明 `imgessl.kugou.com`，在脚本标签中引用 `staticssl.kugou.com` 和 `login-user.kugou.com`；仅检查 HTML，未加载脚本或封面。

证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

官网主机的全部路径随组，包括同主机的榜单、内容介绍和隐私链接的起始请求。官网隐私入口跳转到 `activity.kugou.com`，另域政策正文、商店所列另域隐私请求、下载、会员、直播及其他音乐服务保持原路由。裸域请求不随组。仅检查主页、公开链接与重定向，未播放、登录、开通会员、下载或实测原生 App 流量。首页另域封面 `imgessl.kugou.com`、静态脚本 `staticssl.kugou.com` 和登录脚本 `login-user.kugou.com` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由官网引用）：`kugou.com`、`download.kugou.com`、`m.kugou.com`、`activity.kugou.com`、`vip.kugou.com`、`fanxing.kugou.com`、`5sing.kugou.com`、`tui.kugou.com`、`pulu.kugou.com`、`mp.tencentmusic.com`、`y.qq.com`、`www.kuwo.cn`、`imgessl.kugou.com`、`staticssl.kugou.com`、`login-user.kugou.com`。另检查目标子域、相似标签及伪装后缀。

对照当前离线快照，`imgessl.kugou.com`、`staticssl.kugou.com`、`login-user.kugou.com`在新增规则前后均为 `ChinaMax → 🇨🇳 China-Global`。

## English scope

Only `www.kugou.com` and its paths are covered, including on-host charts and the initial privacy-link request. That entry redirects to `activity.kugou.com`, where the policy content retains its existing route. The bare domain, off-host downloads, store privacy, membership, live streaming and other music services retain their routes. Playback, sign-in, subscriptions, downloads and native-app traffic were not tested.

Off-host cover images on `imgessl.kugou.com` and the script references on `staticssl.kugou.com` and `login-user.kugou.com` retain their routes.
