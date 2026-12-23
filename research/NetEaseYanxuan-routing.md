# 网易严选：公开入口分流依据

基线：`ea5204c55c3b437bde78cf895b297058324f25bb`。新增 `DOMAIN,you.163.com` → `🛍️ 网易严选`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1065178761)：应用介绍列出 `https://you.163.com` 为官网，开发者为网易自营电商、提供者杭州网易妙得科技有限公司；商店隐私链接为 [帮助与客服](https://m.you.163.com/help/new)，匿名 GET HTTP 200，静态壳标题为帮助与客服，未确认隐私正文。
- [网易严选官网](https://you.163.com/) 于 2026-12-23 匿名 HTTPS GET HTTP 200，HTTP 根地址返回 302 至同主机 HTTPS；标题为网易严选，官网静态标签声明 `yanxuan-sdk.nosdn.127.net`、`yanxuan-static.nosdn.127.net`；帮助与客服页静态声明 `cs.you.163.com`、`nos.netease.com`、`yanxuan-item.nosdn.127.net`、`yanxuan-sdk.nosdn.127.net`、`yanxuan-static.nosdn.127.net`、`yanxuan.nosdn.127.net`、`res.wx.qq.com`、`ucmp-static.sf-express.com`。仅读取公开 HTML，不加载/执行资源。

- 2026-12-23 再次匿名 GET [严选官网](https://you.163.com/) HTTP 200、无 Location，HTML 静态声明 `act.you.163.com` 活动主机（不是已访问的链接）；[企业业务公开入口](https://ka.you.163.com/) 和 [企业购公开入口](https://b.you.163.com/) 匿名根页 GET HTTP 200、无 Location，标题分别明确网易严选企业业务和企业购。未进入活动、采购、登录或支付。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官网精确主机全部路径随组，包括同主机商品、商城及可能存在的登录、订单和交易入口，不区分具体功能。另域移动帮助/客服、网易严选素材、微信、快递资源及其他网易服务独立匹配，`music.163.com` 仍走网易云音乐。未登录、访问商品详情、下单、支付、下载、执行资源或实测原生流量，不保证交易及售后功能可用。 另域活动、企业业务与企业购入口保持独立匹配；活动主机仅为官网 HTML 静态声明，后两者仅核对匿名根页，未进入活动、采购、登录或支付流程。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`m.you.163.com`、`cs.you.163.com`、`nos.netease.com`、`yanxuan-item.nosdn.127.net`、`yanxuan-sdk.nosdn.127.net`、`yanxuan-static.nosdn.127.net`、`yanxuan.nosdn.127.net`、`res.wx.qq.com`、`ucmp-static.sf-express.com`、`163.com`、`www.163.com`、`music.163.com`、`act.you.163.com`、`ka.you.163.com`、`b.you.163.com`。前九项来自商店隐私链接、官网及帮助页的静态声明；`163.com`、`www.163.com`、`music.163.com` 为共享根域的隔离对照，并非声称它们为商城依赖。前十一项基线均保持 ChinaMax，`music.163.com` 仍走网易云音乐。 新增活动主机来自官网 HTML 静态声明，两个企业采购主机来自公开匿名根页观测，三项基线均保持 ChinaMax。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only the official exact `you.163.com` host across all paths is covered, including possible sign-in, item and transaction paths. Separate mobile help/customer-service, asset, WeChat, express-delivery and other NetEase hosts retain their existing routes; `music.163.com` remains NetEase Music. Public static declarations do not establish native traffic. Sign-in, item-detail requests, orders, payment, downloads, resource execution and native traffic were not tested.

Separate campaign and enterprise-procurement hosts retain their existing routes; the campaign host was declared in static HTML and only anonymous root pages of the two enterprise sites were inspected. No campaign, procurement, sign-in or payment flow was visited.
