# 快递100：公开入口分流依据

基线：`e480e0b8343ba707bbf14f81a635efe2944a01f9`。新增 `DOMAIN,www.kuaidi100.com`，对应 `📦 快递100` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id458270120)：产品介绍明确列出 `www.kuaidi100.com` 为电脑官网。
- [快递100官网](https://www.kuaidi100.com/)：匿名读取同主机 HTTP 200；页面展示查件、寄件入口，并链接同主机的开放平台入口 `/openapi/api_jump.shtml`、企业介绍 `/enterprise/index.shtml`，以及另域 `api.kuaidi100.com` 和 `b.kuaidi100.com`。仅核对公开链接，未提交信息。
- [快递100用户协议](https://www.kuaidi100.com/about/law.shtml)：公开协议列明官方平台；是同主机的另一个公开路径。
- [快递100官方 API 文档](https://api.kuaidi100.com/document/5f0ffb5ebc8da837cbd8aefc.html)：公开文档列出独立 API 请求主机 `poll.kuaidi100.com`；未调用 API，该主机不纳入。
- 同一首页的公开 HTML 中，注册和用户中心链接使用 `sso.kuaidi100.com`，查件记录链接使用 `buyer.kuaidi100.com`，二维码和小程序图片声明使用 `cdn.kuaidi100.com` 与 `wx.kuaidi100.com`。未进入账号或记录页面，也未加载图片。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，同主机的查询、寄件、开放平台介绍和企业服务页面请求也会匹配。另域账号、查件记录、二维码与小程序素材、API、商家服务和其他快递公司不随组。未查运单、下单、登录、调用 API、支付或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`kuaidi100.com`、`m.kuaidi100.com`、`api.kuaidi100.com`、`poll.kuaidi100.com`、`b.kuaidi100.com`、`sso.kuaidi100.com`、`buyer.kuaidi100.com`、`cdn.kuaidi100.com`、`wx.kuaidi100.com`、`www.sf-express.com`、`www.yto.net.cn`、`www.zto.com`、`www.sto.cn`、`www.jd.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the computer website host `www.kuaidi100.com` is covered. All of its paths follow the rule, including any on-host tracking, shipping, open-platform and enterprise pages. Off-host account (`sso.kuaidi100.com`), tracking-history (`buyer.kuaidi100.com`), and QR-code and mini-program asset hosts (`cdn.kuaidi100.com` and `wx.kuaidi100.com`) retain their routes, as do separate API and merchant hosts and other carriers. Tracking numbers, orders, sign-in, API calls, payment and native-app traffic were not tested.
