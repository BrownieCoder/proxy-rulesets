# 粉笔：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.fenbi.com` → `🖊️ 粉笔`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id584660358)：粉笔。商店隐私入口 [粉笔网隐私政策](https://depot.fenbi.com/fenbi-privacy/index.html) 匿名 GET HTTP 200，正文明确提及粉笔 APP。[官网](https://www.fenbi.com/) 匿名 GET HTTP 200、无 Location，页面同时列出粉笔 APP、考试培训与客户端下载二维码说明。裸域 `https://fenbi.com/` HTTP 200、无 Location，也返回粉笔教育官网标题，无服务端跳转证据。
- 官网公开导航声明 `depot.fenbi.com`、`ircn.fenbi.com`、`spa.fenbi.com`、`weibo.com` 和 `beijing.fenbi.com`、`shanghai.fenbi.com`、`guangdong.fenbi.com`、`jiangsu.fenbi.com`、`zhejiang.fenbi.com`、`sichuan.fenbi.com` 等地区入口；静态标签声明 `fb.fbstatic.cn`、`nodestatic.fbstatic.cn`；HTML 配置还列 `webapi.fenbi.com`、`keapi.fenbi.com`，不据此推断接口调用。`fenbi.com` 为裸域对照。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`www.fenbi.com` 所有路径随组，覆盖同主机公考、事业单位、教师及其他考试产品介绍和可能存在的账户或课程入口。裸域、地区站、另域隐私、投资者、资源及接口声明保持原路由，`weibo.com` 仍走微博。未登录、做题、报名、上课、支付、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`fenbi.com`、`depot.fenbi.com`、`ircn.fenbi.com`、`spa.fenbi.com`、`beijing.fenbi.com`、`shanghai.fenbi.com`、`guangdong.fenbi.com`、`jiangsu.fenbi.com`、`zhejiang.fenbi.com`、`sichuan.fenbi.com`、`fb.fbstatic.cn`、`nodestatic.fbstatic.cn`、`webapi.fenbi.com`、`keapi.fenbi.com`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `www.fenbi.com` match, including multiple exam products and possible account and course pages. The bare host did not redirect. Regional sites, separate privacy, investor, resource and declared API hosts retain prior routes, including Weibo for `weibo.com`. No sign-in, practice, enrollment, lessons, payments, downloads or native traffic tested. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
