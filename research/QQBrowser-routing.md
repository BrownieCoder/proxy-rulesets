# QQ 浏览器：公开入口分流依据

基线：`e00803edeeedeeb4d72ebd503dfcb7c215ec0982`。新增 `DOMAIN,browser.qq.com`，对应 `🌐 QQ 浏览器` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id370139302)：确认腾讯 QQ 浏览器 App，产品介绍明确给出官网 `browser.qq.com`；不据此推断浏览器访问的其他网站也属于此主机。
- [QQ 浏览器官网](https://browser.qq.com/)：匿名访问同主机 HTTP 200。页面展示移动版和桌面版介绍；HTML 引用 `m4.publicimg.browser.qq.com` 图片、`kandian-1258344701.file.myqcloud.com` 脚本及样式入口、`bak.res.qq.com` 视频，并链接另域 `rule.tencent.com`；未加载这些资源或下载安装。
- [腾讯 QQ 浏览器 App 隐私保护指引](https://privacy.tencent.com/document/priview/2491347092a64d7fa00cbc2bf68fbbbb)：腾讯隐私平台另域公开页面确认 QQ 浏览器 App 产品，保留原路由。

- 同一 App Store 页面另列开发者网站 `mb.qq.com` 和[开发者隐私政策链接](https://res.imtt.qq.com/help/iphone/privacy.html)，两者均不同于产品介绍中的 QQ 浏览器官网，也不同于下文腾讯隐私平台链接。

官方资料与匿名观察支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅官网主机的全部路径随组。另域开发者网站、隐私政策、素材、辅助服务及浏览器访问的第三方网站不随组；不按浏览器进程匹配。未下载安装、调用搜索、登录、上传文件或实测原生客户端流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`qq.com`、`www.qq.com`、`m.browser.qq.com`、`m4.publicimg.browser.qq.com`、`kandian-1258344701.file.myqcloud.com`、`bak.res.qq.com`、`rule.tencent.com`、`privacy.tencent.com`、`privacy.qq.com`、`mb.qq.com`、`res.imtt.qq.com`、`shurufa.sogou.com`、`v.qq.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public QQ Browser website host `browser.qq.com` gets a DIRECT-first selector. All paths on that host follow it; the App Store developer site `mb.qq.com`, its listed privacy-policy host `res.imtt.qq.com`, and other separate asset, privacy and service hosts keep their existing routes. This rule does not match the browser process or websites opened through it. Installers, sign-in, search, uploads and native-app traffic were not tested.
