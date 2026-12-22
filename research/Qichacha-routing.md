# 企查查：公开入口分流依据

基线：`a23fe4450213c21836824f1e606c873b29111b17`。新增 `DOMAIN,www.qcc.com` → `🏢 企查查`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id878075397)：企查查，开发者及提供者为企查查科技股份有限公司（QICHACHA TEC CO., LTD.）；商店开发者网站指向 `www.qcc.com`，隐私及会员协议声明 `apph5.qcc.com`，不纳入该主机。
- [企查查官网](https://www.qcc.com/) 于 2026-12-22 匿名 GET 返回 HTTP 200，无跳转，标题为企查查企业信息查询系统；裸域 `https://qcc.com/` 返回 HTTP 301 至 www。只访问公开首页，不提交搜索或登录请求。
- 官网 HTML 静态导航包含 `m.qcc.com`、`news.qcc.com`、`top.qcc.com`、`pro.qcc.com`、`openapi.qcc.com`、`aml.qcc.com`、`help.qcc.com`、`www.qcckyc.com`、`www.qcclegal.com`、`www.biaozhaozhao.com` 及备案站，资源标签声明 `qcc-static.qcc.com`、`co-image.qichacha.com`、`eciapp-img.qichacha.com`；未加载资源或访问业务链接。

- 2026-12-22 再次匿名 GET 官网页面 HTTP 200，静态导航与公开资质链接分别明确 `b.qcc.com`（企业产品中心）及 `up.qcc.com`（营业执照）。[智能体数据平台公开政策](https://agent.qcc.com/privacy-policy) 匿名 HTTP 200，正文说明该平台提供数据集成及调用服务，并明确与企查查主站及开放平台账号的关联。仅核对公开链接与政策，不打开资质文件或调用相关服务。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官网精确主机全部路径随组，包括同主机企业及人员信息、产品介绍、公开协议及可能存在的搜索、账号、会员与交易入口；不区分具体功能。裸域 `qcc.com` 初始请求保持原路由，跳转落地 www 后进入新组；另域 App 隐私与会员协议、移动版、企业风控、开放接口、企业产品中心、资质资源、智能体数据平台、静态素材及关联服务独立匹配，`www.qcclegal.com` 仍走 Final，`aiqicha.baidu.com` 仍走爱企查。未登录、查询具体企业或人员详情、访问资质文件、调用 MCP/CLI、导出报告、购买、下载或实测原生流量，不保证数据、会员或接口可用。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`qcc.com`、`apph5.qcc.com`、`qcc-static.qcc.com`、`news.qcc.com`、`top.qcc.com`、`m.qcc.com`、`pro.qcc.com`、`openapi.qcc.com`、`aml.qcc.com`、`www.qcckyc.com`、`www.qcclegal.com`、`help.qcc.com`、`www.biaozhaozhao.com`、`co-image.qichacha.com`、`eciapp-img.qichacha.com`、`beian.miit.gov.cn`、`aiqicha.baidu.com`、`www.tianyancha.com`、`b.qcc.com`、`up.qcc.com`、`agent.qcc.com`。`qcc.com` 为实测裸域首跳；`apph5.qcc.com` 来自商店隐私/会员协议，其余同品牌、资源与备案主机来自官网静态导航和标签；`aiqicha.baidu.com`、`www.tianyancha.com` 是同类服务隔离对照，不冒称官网引用。新增三个另域来自首页静态导航、资质链接及智能体数据平台公开政策，均保持 ChinaMax。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.qcc.com` and all its paths, including on-host public company/individual information, product, policy and possible account or membership paths, are covered. The bare host retains its original route before redirecting to www. Separate App policy, mobile, API, enterprise-product, qualification-resource, agent-data-platform, asset and related service hosts retain their routes; `www.qcclegal.com` remains Final and `aiqicha.baidu.com` remains Aiqicha. No sign-in, company or individual-detail queries, qualification-file access, MCP/CLI calls, report export, purchase, downloads or native App traffic were tested.
