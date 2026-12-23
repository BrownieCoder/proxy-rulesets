# 天眼查：公开入口分流依据

基线：`ea5204c55c3b437bde78cf895b297058324f25bb`。新增 `DOMAIN,www.tianyancha.com` → `🏢 天眼查`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1048918751)：应用介绍明确列出天眼查网页版 `www.tianyancha.com`。 [天眼查公开隐私政策](https://static.tianyancha.com/webview/rights_privacy_v3.html) 匿名 GET HTTP 200，正文将北京金堤科技运营的官网与 App 并列，并明确官网主机；政策静态链接列出 `m.tianyancha.com` 隐私摘要及 `lbsyun.baidu.com` 第三方政策相关链接。
- [官方首页](https://www.tianyancha.com/) 于 2026-12-23 匿名 GET HTTP 200、无 Location，标题为天眼查商业查询平台；`https://tianyancha.com/` 返回 HTTP 301 至 www，仅记录首跳。首页 HTML 静态声明 `cdn.tianyancha.com`、`capi.tianyancha.com`、`napi-huawei.tianyancha.com`、`tyc-fe-cdn.tianyancha.com`、`sitemap.tianyancha.com`、`www.jindidata.com`、`app.mokahr.com` 等链接/资源主机；未请求任何资源或业务链接。
- [另一官方隐私政策](https://static.tianyancha.com/webview/rights_privacy.html) 匿名 GET HTTP 200，正文并列天眼查网页版/APP 和天眼企服，并明确另域 `www.tianyanqifu.com`，不将关联产品扩大至本规则。

- 2026-12-23 再次匿名核验：[客户端下载介绍](https://app.tianyancha.com/) HTTP 200，公开导航实际声明 `pro.tianyancha.com`（专业版）、`open.tianyancha.com`（API 入口）、`cache.tianyancha.com`（报告样例）及 `kfzhx.tianyancha.com`（在线咨询）；[专业版介绍](https://mpro.tianyancha.com/) HTTP 200、无跳转。[开放平台根入口](https://open.tianyancha.com/) 返回 HTTP 302 至 [www 数据产品公开介绍](https://www.tianyancha.com/data)，单独匿名 GET 落地 HTTP 200、无再跳转。仅访问公开介绍和核对导航，不请求具体企业、API、报告文件、咨询或登录。[天眼查用户协议](https://static.tianyancha.com/webview/useragreement_v1.html) 2026-09-07 更新、2026-09-14 生效，第七部分第 4 项第 (1) 小项及第 8 项涉及网络访问、主体/IP 地域，以及数据储存和使用条件。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官网精确主机全部路径随组，包括同主机企业及人员信息、产品介绍和可能存在的搜索、账号、会员及订单入口，非主 App 专属流量。裸域 `tianyancha.com` 初始请求保持原路由，跳转落地 www 后进入新组；另域隐私、移动版、素材、静态声明接口、网站地图、集团与关联企服、第三方招聘及地图开放平台独立匹配，`www.qcc.com` 仍走企查查。未搜索具体企业或个人、登录、查询/导出报告、购买、调用接口、下载或实测原生流量，不保证业务功能可用。 另域客户端下载、专业版、报告样例和在线咨询保持原路由；开放平台 `open.tianyancha.com` 首跳保持 ChinaMax，落地 `www.tianyancha.com/data` 因精确 www 主机进入天眼查策略组。未请求 API 或报告文件。网络出口须遵守[天眼查用户协议](https://static.tianyancha.com/webview/useragreement_v1.html)第七部分第 4(1)、8 项的实际访问及数据使用条件；本配置不赋予访问资格或数据使用许可，不应用于绕过平台限制，具体地域定义以协议为准。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`tianyancha.com`、`static.tianyancha.com`、`m.tianyancha.com`、`cdn.tianyancha.com`、`capi.tianyancha.com`、`napi-huawei.tianyancha.com`、`tyc-fe-cdn.tianyancha.com`、`www.jindidata.com`、`www.tianyanqifu.com`、`www.qcc.com`、`app.mokahr.com`、`lbsyun.baidu.com`、`sitemap.tianyancha.com`、`app.tianyancha.com`、`mpro.tianyancha.com`、`pro.tianyancha.com`、`open.tianyancha.com`、`cache.tianyancha.com`、`kfzhx.tianyancha.com`。裸域来自实测首跳；`static.tianyancha.com`、`m.tianyancha.com`、`lbsyun.baidu.com`、`www.tianyanqifu.com` 来自官方政策及公开链接；其余天眼查静态声明、集团、招聘与站点地图主机来自首页静态标签，不推断原生接口功能；`www.qcc.com` 是同类服务隔离对照（不是官网引用）。基线所有上述对照保持 ChinaMax，`www.qcc.com` 保持企查查。 新增六域来自公开下载介绍、专业版介绍、开放平台首跳及公开导航声明，基线均保持 ChinaMax；`www.tianyancha.com/data` 是同主机落地，不是另一个域名对照。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only the official web entry `www.tianyancha.com` and all its paths are covered, including company and individual information, product and possible search, account, membership and order paths. The bare host retains its route before redirecting to www. Separate privacy, mobile, static assets and declared interface hosts, sitemap, group and related enterprise-service hosts, third-party recruitment and map platform hosts retain their routes; `www.qcc.com` remains Qichacha. No company or individual searches, sign-in, report retrieval/export, purchasing, interface calls, downloads or native App traffic were tested.

Separate app-download, professional-edition, report-sample and online-support hosts retain their existing routes. The observed Open Platform redirect starts on `open.tianyancha.com` (unchanged ChinaMax) and lands on `www.tianyancha.com/data` (Tianyancha group, since all paths on www match). Only public introductory pages and navigation were inspected; no API, report file or sign-in was accessed. Network egress must comply with the platform’s [User Agreement](https://static.tianyancha.com/webview/useragreement_v1.html), section VII, items 4(1) and 8, including its network access, entity/IP location and data storage/use conditions. Routing does not confer access eligibility or permission to use data and must not be used to bypass platform restrictions. Refer to the agreement for geographic definitions.
