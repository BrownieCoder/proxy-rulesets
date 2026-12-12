# 爱企查：公开入口分流依据

基线：`41acc4cdd0a671deff2292ebed7741adb905e7ca`。新增 `DOMAIN,aiqicha.baidu.com`，对应 `🏢 爱企查` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1527039353)：确认爱企查 App，开发者网站和应用介绍中所列交易、续费、隐私入口使用 `aiqicha.baidu.com`；App Store 单独列出的开发者隐私政策链接使用 `www.baidu.com`。
- [爱企查官网](https://aiqicha.baidu.com/)：匿名访问 HTTP 200，可见爱企查标题。HTML 声明另域百度登录与资源引用，包括 `passport.baidu.com`、`wappass.baidu.com` 和 `xinpub.cdn.bcebos.com`；未加载这些资源。
- [爱企查交易服务协议入口](https://aiqicha.baidu.com/commercial/protocol)：匿名访问 HTTP 200、同主机页面标题为「交易服务协议 - 爱企查」；该页面主体为脚本入口，未核对协议正文。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

同主机所有路径（含官网、交易协议和同主机隐私入口请求）随组；无法按 URL 路径区分同主机 API。另域百度通用隐私、登录、静态资源及其他业务主机不另纳入。未验证脚本渲染、企业查询、登录、会员、付款或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`www.baidu.com`、`passport.baidu.com`、`wappass.baidu.com`、`api.baidu.com`、`xinpub.cdn.bcebos.com`、`dlswbr.baidu.com`、`sofire.bdstatic.com`、`hm.baidu.com`、`map.baidu.com`、`pan.baidu.com`、`tieba.baidu.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `aiqicha.baidu.com` gets a DIRECT-first selector. All its paths follow the group, including same-host policies or APIs. Other hosts for Baidu's general privacy page, accounts, assets, and services retain existing routes. Public page shells were observed; rendering, enterprise queries, sign-in, subscriptions, payment and native-app traffic were not tested.
