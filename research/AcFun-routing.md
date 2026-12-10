# AcFun：公开入口分流依据

基线：`27c9860b02f346f9e96323c42062275dbf085ae2`。新增 `DOMAIN,www.acfun.cn`，对应 `📺 AcFun` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id894974941)：确认 AcFun App，所列开发者隐私入口指向 `www.acfun.cn`；不把该链接称为开发者网站，也不据此推断播放流量。
- [AcFun 官网](https://www.acfun.cn/)：匿名读取首页和同主机[帮助页](https://www.acfun.cn/about/help)返回 HTTP 200。公开 HTML 引用 `ali-imgs.acfun.cn`、`h1.static.yximgs.com`、`cdnfile.aixifan.com` 和 `cdn.aixifan.com` 的另域素材；未加载资源或播放。
- [AcFun 客户端介绍](https://open.app.acfun.cn/)：另域公开页面提供客户端介绍；该主机不随组，未下载安装。
- 首页公开索引显示直播导航指向 `live.acfun.cn`，创作者与投稿导航指向 `member.acfun.cn`；部分配图引用 `imgs.aixifan.com`。只核对链接与图片声明，未访问相应功能或加载图片。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，包括同主机的公开首页、帮助和 App Store 所列隐私入口。首页导航本身随组；点击后对 `live.acfun.cn`（直播）或 `member.acfun.cn`（创作者、投稿）的另域请求独立匹配。`imgs.aixifan.com` 等另域素材、客户端介绍、移动站及其他视频服务不随组；不能据此推断播放地址或实际视频传输。未下载安装、登录、观看、上传或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`acfun.cn`、`m.acfun.cn`、`open.app.acfun.cn`、`ali-imgs.acfun.cn`、`h1.static.yximgs.com`、`cdnfile.aixifan.com`、`cdn.aixifan.com`、`live.acfun.cn`、`member.acfun.cn`、`imgs.aixifan.com`、`www.kuaishou.com`、`www.bilibili.com`、`www.douyu.com`、`www.huya.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public website host `www.acfun.cn` is covered, including its on-host homepage, help and the App Store's listed privacy entry. The homepage navigation is on-host, but requests to `live.acfun.cn` (live) and `member.acfun.cn` (creator and upload links) are routed separately. The image host `imgs.aixifan.com` and other off-host assets, client information, mobile and video-service hosts retain their routes. Installation, sign-in, playback, uploads and native-app traffic were not tested.
