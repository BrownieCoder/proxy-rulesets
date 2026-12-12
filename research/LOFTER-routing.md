# 网易 LOFTER：公开入口分流依据

基线：`e00803edeeedeeb4d72ebd503dfcb7c215ec0982`。新增 `DOMAIN,www.lofter.com`，对应 `🎨 网易 LOFTER` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id494514224)：确认网易 LOFTER App；产品说明所列会员、续费和隐私链接使用 `www.lofter.com`，不据此推断客户端流量。
- [网易 LOFTER 官网](https://www.lofter.com/)：匿名根页跳转到同主机 `/front/login`，返回 HTTP 200 页面；HTML 引用 `lofter.lf127.net` 和 `urswebzj.nosdn.127.net` 等另域资源，未加载资源或提交登录。
- [网易 LOFTER 隐私政策](https://www.lofter.com/cms/149798/privacyPolicy.html)：公开同主机页面载明运营主体并说明网站与 App；引向另域的网易通用政策不随组。

- [网易 LOFTER 活动页](https://www.lofter.com/login_design)将官方博客及招聘入口链接到 `i.lofter.com`；[公开产品介绍页](https://www.lofter.com/selection?id=978100&urschecked=true)引用 `imglf.lf127.net` 和 `imglf1.lf127.net` 的图片，未加载。

官方资料与匿名观察支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅官网主机的全部路径随组，包括同主机登录页面和隐私政策请求。个人博客子域、另域官方博客和招聘入口、另域素材、统一账号及其他网易服务保持原路由。未登录、发布、上传、订阅、付款或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`lofter.com`、`lofter.lf127.net`、`i.lofter.com`、`imglf.lf127.net`、`imglf1.lf127.net`、`urswebzj.nosdn.127.net`、`easyreadfs.nosdn.127.net`、`s6.music.126.net`、`l.bst.126.net`、`gb.corp.163.com`、`login.163.com`、`mail.163.com`、`music.163.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.lofter.com` gets a DIRECT-first selector. The same-host sign-in page and privacy policy follow it, but personal-blog subdomains, the official blog and careers links on `i.lofter.com`, off-host assets (including the two image hosts), shared accounts and other NetEase sites retain their current routes. No sign-in, publishing, upload, subscription, payment or native-app traffic was tested.
