# 前程无忧：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.51job.com` → `💼 前程无忧`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id415443644)：前程无忧求职 App 的国区条目，开发者展示与品牌相符；所列隐私链接在另域 `login.51job.com`。
- [前程无忧官网](https://www.51job.com/)：匿名读取 HTTP 200 的公开门户，不跟随详情；其导航分别指向 `we.51job.com`、`jobs.51job.com`、`ehire.51job.com`，页面另引用 `js.51jobcdn.com`、`fecdn.51jobcdn.com` 等素材，未加载。

- [中国区 App Store 产品说明](https://apps.apple.com/cn/app/id415443644)列出手机站 `m.51job.com`，[校园招聘页面](https://xy.51job.com/default-xs.php)使用另域 `xy.51job.com`；未访问岗位详情或投递。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机的全部路径随组。同品牌的另域求职、岗位、企业招聘、账号与素材请求不随组；未访问简历或职位详情，未登录、投递、招聘、下载或实测原生 App 流量。另域手机站 `m.51job.com` 与校园招聘 `xy.51job.com` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`51job.com`、`login.51job.com`、`we.51job.com`、`jobs.51job.com`、`ehire.51job.com`、`js.51jobcdn.com`、`fecdn.51jobcdn.com`、`imgjl.51jobcdn.com`、`www.zhaopin.com`、`m.51job.com`、`xy.51job.com`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`m.51job.com` 为 `ChinaMax → 🇨🇳 China-Global`；`xy.51job.com` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `www.51job.com` and its paths are covered. Separate search, job, recruiter, account and asset hosts retain their routes. No résumé or job detail, sign-in, application, recruitment, download or native traffic was tested.

The separate mobile site `m.51job.com` and campus recruitment site `xy.51job.com` retain their routes.
