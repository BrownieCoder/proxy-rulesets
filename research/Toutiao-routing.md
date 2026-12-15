# 今日头条：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.toutiao.com` → `📰 今日头条`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id529092160)：今日头条条目说明品牌官网与另域头条号 `mp.toutiao.com`，公开列出 `www.toutiao.com` 的隐私及用户协议入口；没有把另域会员协议列作同主机业务。
- [今日头条官网](https://www.toutiao.com/)：匿名读取 HTTP 200 的静态网页壳；公开 HTML 在脚本、图标标签中分别引用 `unpkg.byted-static.com` 和 `sf3-cdn-tos.douyinstatic.com`，未请求这些资源。

- [今日头条移动入口](https://m.toutiao.com/)的匿名首页请求跳转到 `www.toutiao.com`。两个请求分别按主机匹配。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机的全部路径随组。裸域、另域头条号、共享静态资源与另域会员协议不随组。仅阅读公开页面和链接，未加载脚本、浏览个性化内容、登录、支付、播放或测量原生 App 流量。移动入口 `m.toutiao.com` 的首跳保留原路由；重定向到 `www.toutiao.com` 后，官网请求才随组。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`toutiao.com`、`mp.toutiao.com`、`unpkg.byted-static.com`、`sf3-cdn-tos.douyinstatic.com`、`ttwid.bytedance.com`、`lf9-cdn-tos.draftstatic.com`、`lf3-cdn-tos.draftstatic.com`、`news.qq.com`、`m.toutiao.com`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`m.toutiao.com` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only the website host `www.toutiao.com` and its paths are covered. The bare domain, creator site, shared assets and off-host membership agreements retain their routes. No assets, sign-in, personalised feeds, playback, payments or native traffic were tested.

The initial `m.toutiao.com` request retains its existing route; only the request after redirection to `www.toutiao.com` uses the Toutiao selector.
