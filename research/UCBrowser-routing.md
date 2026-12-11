# UC 浏览器：公开入口分流依据

基线：`7e11c4b4d3e6ecba44640e2a66ad1c2431fe6b26`。新增 `DOMAIN,www.uc.cn` → `🔎 UC 浏览器`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id586871187)：所列开发者网站首先访问裸域 `uc.cn`，匿名复核返回 HTTP 301 指向 `www.uc.cn`；所列隐私链接使用另域 `terms.alicdn.com`。
- [UC 浏览器官网](https://www.uc.cn/)：同主机 HTTP 200；公开 HTML 实际引用 `peco-img.uc.cn`、`image.uc.cn`、`images.uc.cn`、`g.alicdn.com`，另有客服和跨站入口。未加载资源或跟随这些入口。
- [UC 基本隐私政策](https://terms.alicdn.com/legal-agreement/terms/c_platform_service_agreement/20230410160156152/20230410160156152.html)：另域公开政策明确列出 `www.uc.cn` 作为官网，其政策主机不纳入。

- [UC 网盘网页版指南](https://drive.uc.cn/b/article?id=04773b0a2fde4ee1a210b044dc89e891)把网页入口列为 `drive.uc.cn`；这与 `www.uc.cn` 上的网盘产品介绍是不同主机。未测试登录、传输或文件操作。

以上证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括同主机的浏览器、搜索或网盘等产品介绍。裸域起始请求、另域政策、客服、素材和其他服务不随组；用 UC 浏览器打开的第三方网站也不会因浏览器名称被纳入。未下载安装、登录、搜索、传输文件或实测原生 App 流量。官网的网盘介绍页随组，另域网页版 `drive.uc.cn` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求分别匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（不等同于当前网页实际引用）：`uc.cn`、`terms.alicdn.com`、`cs-center.uc.cn`、`peco-img.uc.cn`、`image.uc.cn`、`images.uc.cn`、`g.alicdn.com`、`www.ucweb.com`、`weibo.com`、`track.uc.cn`、`px-intl.ucweb.com`、`browser.qq.com`、`drive.uc.cn`。另核对目标的子域、相似标签及伪装后缀。

按上述基线做离线域名首匹配，`drive.uc.cn`在加入本规则前后均为 `ChinaMax → 🇨🇳 China-Global`。

## English scope

Only `www.uc.cn` is covered, including all on-host product pages. The initial bare-domain request and separate privacy, support and asset hosts retain their routes, as do third-party sites opened in UC Browser. Installation, sign-in, search, file transfers and native-app traffic were not tested.

The on-host cloud-drive product introduction is covered; the separate UC Drive website `drive.uc.cn` retains its existing route.
