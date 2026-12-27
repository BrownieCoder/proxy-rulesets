# 即刻：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.okjike.com` → `💡 即刻`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：即刻 App](https://apps.apple.com/cn/app/id966129812) 的应用介绍明确列出 `www.okjike.com` 为官网，开发者隐私政策声明另域 `post.jellow.club`；`apps.apple.com` 是商店主机。
- [即刻官网](https://www.okjike.com/) 与 [裸域](https://okjike.com/) 匿名 HTTPS GET 均返回 HTTP 200、无 Location，标题均为即刻 App；不能把裸域视作 www 的 HTTP 跳转。官网静态链接含 `m.okjike.com`、`post.okjike.com`、`web.okjike.com`、`post.jellow.club`、`cdn.jellow.site`、`cdnv2.ruguoapp.com`、`mp.weixin.qq.com`、`weibo.com`、`zhuanlan.zhihu.com`、`jinshuju.net`，资源标签另有 `static.codefuture.top`。不请求社交内容、表单或资源链接。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅 www 官网全部路径随组，包括同主机的产品介绍和可能存在的下载、账号及内容入口。裸域 `okjike.com` 单独返回首页，保持原路由；另域网页版、移动端、协议、资源、第三方社交及表单主机独立匹配。未登录、查看用户动态、发帖、下载或实测原生 App。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`okjike.com`、`m.okjike.com`、`post.okjike.com`、`web.okjike.com`、`post.jellow.club`、`cdn.jellow.site`、`cdnv2.ruguoapp.com`、`mp.weixin.qq.com`、`jinshuju.net`。
- `MATCH → 🧭 Final`：`static.codefuture.top`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `Zhihu → 💡 知乎`：`zhuanlan.zhihu.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `www.okjike.com` are covered, including product and possible download, account or content pages. The bare host served its own homepage without an HTTP redirect and keeps its original route. Separate web, mobile, policy, asset, social and form hosts match independently. No sign-in, user feeds, posting, downloads or native traffic were tested. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
