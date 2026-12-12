# 智联招聘：公开入口分流依据

基线：`1556733af715a47c71b32d90ba8d7d30b1421cac`。新增 `DOMAIN,www.zhaopin.com`，对应 `💼 智联招聘` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id488033535)：确认智联招聘 App 及 `zhaopin.com` 品牌，所列隐私链接使用另域 `m.zhaopin.com`；不据此推断客户端流量。
- [智联招聘官网 App 介绍](https://www.zhaopin.com/mobile/)：官方页面的公开网页索引展示智联招聘 App 下载介绍，并列有另域 `rd6.zhaopin.com`、`webapp.zhaopin.com` 的链接和 `fecdn4.zhaopin.cn` 素材。匿名直接读取官网和同主机 App 介绍页返回 HTTP 200 的安全验证页，没有跳转；没有尝试绕过、下载安装或使用招聘功能。
- 官网 App 介绍页的公开索引中，常见问题和联系入口指向 `dianping.zhaopin.com`；[智联招聘首页](https://www.zhaopin.com/)的公开索引则将职 Q 链接指向 `zq.zhaopin.com`。未访问这些链接或验证站内功能。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机全部路径随组，包括同主机的 App 介绍、招聘或其他页面请求。另域隐私、账号、校招、企业介绍、素材、帮助和联系入口（`dianping.zhaopin.com`）及职 Q（`zq.zhaopin.com`），以及脉脉、BOSS 直聘等服务不随组。匿名直连首页和 App 介绍页出现安全验证，未尝试绕过；未实测登录、查阅职位、上传简历、投递、下载或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`zhaopin.com`、`m.zhaopin.com`、`rd6.zhaopin.com`、`webapp.zhaopin.com`、`passport.zhaopin.com`、`ai.zhaopin.com`、`xiaoyuan.zhaopin.com`、`dianping.zhaopin.com`、`zq.zhaopin.com`、`fecdn4.zhaopin.cn`、`fecdn5.zhaopin.cn`、`maimai.cn`、`www.zhipin.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public website host `www.zhaopin.com` is covered, including its on-host app information and any recruiting pages on that host. Separate privacy, account, campus-recruitment, company-information and asset hosts, the help and contact links on `dianping.zhaopin.com`, the ZhiQ community link on `zq.zhaopin.com`, and other recruiting platforms keep their existing routes. Direct anonymous requests encountered a security verification page. Sign-in, listings, resumes, applications, downloads and native-app traffic were not tested.
