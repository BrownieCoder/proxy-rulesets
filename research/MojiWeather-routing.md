# 墨迹天气：公开入口分流依据

基线：`a8398763bbaabf4490e59e826cc827804eacaaea`。新增 `DOMAIN,www.moji.com`，对应 `🌦 墨迹天气` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id434209233)：确认墨迹天气 App，开发者网站使用 `www.moji.com`；隐私政策链接使用另域 `html5.moji.com`。
- [墨迹官网](https://www.moji.com/)：匿名访问落地同主机 `/zh-CN`，HTTP 200；可见国内版、国际版及企业页面入口，HTML 引用另域 `w3-cdn-files.moji.com` 和 `oss4bpc.moji.com`，也链接 `www.mojicb.com`。未加载这些资源。
- [墨迹天气 App 介绍](https://www.moji.com/zh-CN/weather/APP)：官网实际链接此同主机 HTTP 200 页面，标题为「墨迹天气APP下载」；未获取安装包。
- [墨迹天气查询站](https://tianqi.moji.com/)：提供天气查询的另域入口，不随本组。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机全部路径随组，含国内版、国际版、会员及企业介绍页面。另域天气查询站、App Store 所列隐私链接、素材、下载和商业气象主机不另纳入。未实测天气数据、定位、预警、登录、支付、安装包或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`moji.com`、`html5.moji.com`、`tianqi.moji.com`、`w3-cdn-files.moji.com`、`oss4bpc.moji.com`、`www.mojicb.com`、`h5tq.moji.com`、`download.moji001.com`、`designer.moji.com`、`miniweb.cntv.cn` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.moji.com` gets a DIRECT-first selector. All paths on the developer website follow it, including domestic and international app pages, membership and company pages. The separate forecast, privacy, download, asset and commercial-weather hosts keep their existing routes. Forecasts, location, alerts, sign-in, payment, downloads and native-app traffic were not tested.
