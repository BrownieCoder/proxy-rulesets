# 58同城：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.58.com` → `🏙️ 58同城`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id480079300)：本条目为 58 同城；隐私链接使用另域 `helps.58.com`，未验证另一主机的政策正文。
- [58 同城城市目录](https://www.58.com/changecity.html)：同主机城市选择本次匿名 HTTP 200；静态页面声明另域 `c.58cdn.com.cn` 样式、`down.58.com` 和 `tracklog.58.com` 脚本，未加载。
- [58 同城官网入口](https://www.58.com/)：本次匿名起始 HTTP 302 到 `hk.58.com`；公开索引可落到 `bj.58.com`，均为另域且不是本规则目标。

- [58 同城招聘目录](https://www.58.com/job/index.html)的公开链接将发布招聘和登记简历分别指向 `post.58.com` 与 `jianli.58.com`；未打开目的地或访问简历。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅 `www.58.com` 本身的全部路径随组，包括城市选择；匿名首页本次重定向至港站，另有公开索引呈北京站。各城市、隐私、认证和素材另域不随组；未发帖、求职、交易、登录、下载或测量原生流量。同主机的招聘目录随组；另域发布招聘 `post.58.com` 和登记简历 `jianli.58.com` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`58.com`、`hk.58.com`、`bj.58.com`、`helps.58.com`、`c.58cdn.com.cn`、`down.58.com`、`tracklog.58.com`、`passport.58.com`、`www.anjuke.com`、`post.58.com`、`jianli.58.com`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`post.58.com` 为 `ChinaMax → 🇨🇳 China-Global`；`jianli.58.com` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `www.58.com` and its paths, including the city selector, are covered. This anonymous homepage request redirected to the Hong Kong city host; indexed results also show Beijing. City sites and off-host privacy, authentication and assets are not covered. No posting, job applications, transactions, sign-in, downloads or native traffic were tested.

The same-host job directory is covered; the separate job-posting host `post.58.com` and résumé host `jianli.58.com` retain their routes.
