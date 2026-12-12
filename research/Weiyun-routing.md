# 腾讯微云：公开入口分流依据

基线：`27c9860b02f346f9e96323c42062275dbf085ae2`。新增 `DOMAIN,www.weiyun.com`，对应 `☁️ 腾讯微云` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id522700349)：公开商店页面将 `www.weiyun.com` 列为开发者网站，产品说明引用同主机会员协议，所列开发者隐私链接另在 `www.tencent.com`。
- [腾讯微云官网](https://www.weiyun.com/)：匿名读取同主机 HTTP 200；页面含登录入口说明。公开 HTML 中另有 `docs.qq.com` 隐私链接，以及 `imgcache.qq.com` 素材和 `kf.qq.com` 客服链接；仅核对声明，未登录或加载资源。
- [腾讯微云隐私保护指引](https://www.weiyun.com/xy-privacy.html)：另有同主机公开隐私指引；它与商店和官网首页列出的另域隐私链接是不同入口。
- [腾讯微云公开登录页](https://www.weiyun.com/qtrans/login.html)本身在 `www.weiyun.com`；其公开 HTML 的 iframe 指向另域 `ui.ptlogin2.weiyun.com`。只读取外围页面，未加载 iframe 或登录。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，包括同主机的首页、帮助、会员协议、隐私指引及外围登录页 `/qtrans/login.html`。内嵌 iframe 对 `ui.ptlogin2.weiyun.com` 的请求独立匹配；App Store 和首页所列的另域隐私链接、另域素材、客服及其他网盘服务均不随组。未登录、上传、下载、同步、打开分享链接或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`weiyun.com`、`img.weiyun.com`、`ui.ptlogin2.weiyun.com`、`www.tencent.com`、`docs.qq.com`、`imgcache.qq.com`、`qzonestyle.gtimg.cn`、`kf.qq.com`、`cloud.tencent.com`、`www.qq.com`、`pan.baidu.com`、`www.alipan.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public website host `www.weiyun.com` is covered, including its on-host help, membership terms, privacy guidance and outer login page `/qtrans/login.html`. Its embedded iframe request to `ui.ptlogin2.weiyun.com` is routed separately. Off-host privacy links from the App Store and homepage, assets, support and other cloud storage hosts retain their routes. Sign-in, uploads, downloads, sync, shares and native-app traffic were not tested.
