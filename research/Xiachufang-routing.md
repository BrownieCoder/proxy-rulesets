# 下厨房：公开入口分流依据

基线：`a8398763bbaabf4490e59e826cc827804eacaaea`。新增 `DOMAIN,www.xiachufang.com`，对应 `🍳 下厨房` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id460979760)：确认下厨房 App，开发者网站和隐私政策链接均使用 `www.xiachufang.com`。
- [下厨房官网](https://www.xiachufang.com/)：匿名访问同主机返回 HTTP 200、标题为「下厨房」。HTML 引用移动替代页 `m.xiachufang.com`，以及 `i2.chuimg.com` 的图片、`sv2.chuimg.com` 的脚本和 `s.chuimg.com` 的资源；未加载这些资源。
- [下厨房公开隐私政策](https://www.xiachufang.com/privacy_policy/)：匿名访问同主机返回 HTTP 200，公开政策说明适用于下厨房网站与 App，并引用另域 `m.xiachufang.com`；不以此推断全部 App 流量。
- [官网登录页](https://www.xiachufang.com/auth/login/)在同主机提供手机／邮箱登录入口；官网 HTML 中的 QQ、微博登录链接也指向同主机 `/social/`。只核对公开页面和链接，未跟随第三方登录链接或提交表单。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机全部路径随组，包括菜谱、隐私政策和登录发起入口（手机／邮箱 `/auth/login/`、QQ／微博 `/social/`）。后续若请求另域认证主机，按该主机独立匹配；移动站、另域资源和其他主机也维持原路由。仅核对公开页面和链接，未实测认证流程、发布、订阅、付款或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`xiachufang.com`、`m.xiachufang.com`、`blog.xiachufang.com`、`i2.chuimg.com`、`s.chuimg.com`、`sv2.chuimg.com`、`dup.baidustatic.com`、`site.douban.com`、`www.douban.com`、`xiachufang.jobs.feishu.cn` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.xiachufang.com` gets a DIRECT-first selector. All requests on that host follow the group, including recipe pages, the privacy policy, the phone/email sign-in page (`/auth/login/`), and the QQ/Weibo sign-in links' initial request to `/social/`. Any later requests to a different authentication host match independently, as do separate mobile and asset hosts. Only public links were checked; authentication, publishing, subscriptions, payment and native-app traffic were not tested.
