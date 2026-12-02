# 大麦：公开入口分流依据

基线：`41acc4cdd0a671deff2292ebed7741adb905e7ca`。新增 `DOMAIN,www.damai.cn`，对应 `🎫 大麦` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [大麦官网](https://www.damai.cn/)：匿名访问同主机返回 HTTP 200，页面显示大麦网。HTML 链接另域 `search.damai.cn`、`passport.damai.cn`、`orders.damai.cn`、`m.damai.cn`、`t.damai.cn`，并引用阿里共享 CDN。未执行页面脚本或操作这些服务。
- [中国区 App Store](https://apps.apple.com/cn/app/id513829338)：确认大麦 App；开发者网站是 `m.damai.cn`，隐私链接是 `help.damai.cn`，均不是本规则主机。
- [App Store 所列隐私入口](https://help.damai.cn/helpPageH5Context.htm?pageId=40)：匿名访问最终到 `terms.alicdn.com`；《大麦基本功能隐私政策》明确列出官网 `www.damai.cn`。最终隐私政策页面并不随组。
- [UCI 2026 场地自行车世锦赛技术指南（第 10 页）](https://assets.ctfassets.net/761l7gh5x5an/JXoBHI7jPLpAGSWIfJlcO/3b7ab343429abde0caee04ebd3bad679/Technical_Guide_2026_Tissot_UCI_Track_World_Championships__24.09.2026_.pdf#page=10)曾把 `detail.damai.cn` 列为中国大陆购票入口；[大麦公开项目页](https://item.damai.cn/item/project.htm?id=217814033)的匿名访问返回同主机 `item.damai.cn` 和大麦网项目标题。均只用于确认别域边界，不说明当前票况，未验证购票流程。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅官网主机上的全部路径随组。另域搜索、登录、订单、票务详情、移动端、隐私入口及其落地主机、共享 CDN 不另纳入。未验证登录、抢票、出票、支付或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`damai.cn`、`m.damai.cn`、`help.damai.cn`、`passport.damai.cn`、`orders.damai.cn`、`search.damai.cn`、`detail.damai.cn`、`item.damai.cn`、`t.damai.cn`、`g.alicdn.com`、`gw.alicdn.com`、`img.alicdn.com`、`terms.alicdn.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.damai.cn` gets a DIRECT-first selector. Separate hosts for mobile pages, accounts, search, orders, privacy, ticket details (`detail.damai.cn`, `item.damai.cn`), and the shared Alibaba CDNs keep their existing routes. Native-app traffic, sign-in, ticket queues, ticket issuance and payment were not tested.
