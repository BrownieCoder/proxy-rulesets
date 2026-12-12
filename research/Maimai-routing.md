# 脉脉：公开入口分流依据

基线：`e480e0b8343ba707bbf14f81a635efe2944a01f9`。新增 `DOMAIN,maimai.cn`，对应 `💼 脉脉` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id718659370)：确认 Taou 的脉脉 App；产品介绍列出 `maimai.cn` 上的隐私与会员协议入口。
- [脉脉官网](https://maimai.cn/)：匿名读取同主机 HTTP 200。公开导航展示求职、招聘、社区和商业服务；HTML 引用 `i9.taou.com`、`s.taou.com`，并链接 `maimai.jobs.feishu.cn`，未加载素材或访问飞书招聘站。
- [脉脉隐私政策](https://maimai.cn/maimai_privacy_policy)：匿名跟随同主机跳转后返回 HTTP 200，公开政策将脉脉网站与 App 列为运营方的服务入口。
- [脉脉人才洞察](https://maimai.cn/n/platform/homepage/insights)：页面本身在 `maimai.cn`；多篇历史报告的原文链接指向 `mp.weixin.qq.com`。只核对链接，未访问原文。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，包括同主机的隐私政策页面及同主机上的求职、招聘、社区、人才洞察或商业服务请求。另域素材、飞书招聘入口、`mp.weixin.qq.com` 上的报告原文、脉脉子域和其他招聘平台不随组。未登录、提交简历、发布岗位、购买会员或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`www.maimai.cn`、`m.maimai.cn`、`h3.maimai.cn`、`i9.taou.com`、`s.taou.com`、`maimai.jobs.feishu.cn`、`mp.weixin.qq.com`、`www.zhipin.com`、`www.zhaopin.com`、`www.liepin.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public website host `maimai.cn` is covered, including its on-host privacy policy and any job, recruiting, community, talent insights or business paths on that host. Historical reports linked on `mp.weixin.qq.com` keep their existing routes, as do subdomains, asset hosts, the off-host Feishu careers link and other recruiting platforms. Sign-in, resume submissions, job posting, subscriptions and native-app traffic were not tested.
