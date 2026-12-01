# 星巴克中国：公开入口分流依据

基线：`85899a4adcf21d02f289a00bd40f033c691cdd4d`。新增 `DOMAIN,www.starbucks.com.cn`，对应 `☕ 星巴克中国` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [星巴克中国官网](https://www.starbucks.com.cn/)：公开首页链接同主机的门店 `/stores/`、账户 `/account/`、菜单与 App 页面，同时引用另域官网素材及烘焙工坊。
- 官网首页同时链接另域 `tb.cn`（会员星礼包）与 `www.nestle.com.cn`（星巴克授权咖啡服务）。仅检查链接，未打开另域或验证购物流程。
- [星巴克中国移动应用](https://www.starbucks.com.cn/apps/)：该页面的脚本文本包含 iOS 商店和另域 Android 应用商店入口；未执行下载脚本或获取安装文件。
- [中国区 App Store](https://apps.apple.com/cn/app/id499819758)：确认星巴克中国客户端；开发者网站和开发者隐私链接均使用 `www.starbucks.com.cn`。
- [星巴克中国隐私政策页面](https://www.starbucks.com.cn/help/legal/privacy-policy/)：公开页面引用另域 `artwork.starbucks.com.cn` 的 iframe；只覆盖发往官网主机的请求，不纳入 iframe 主机。

证据支持公开主机的归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机所有路径（含门店、菜单、账户、移动应用和隐私页面）均随组。独立烘焙工坊、隐私 iframe、素材、第三方商店及其他服务主机不另纳入。未验证下载、登录、会员码、下单、支付或配送链路。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机跳转独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`starbucks.com.cn`、`www.starbucks.com`、`roastery.starbucks.com.cn`、`artwork.starbucks.com.cn`、`www-static.chinacdn.starbucks.com.cn`、`active.starbucks.com.cn`、`bff.starbucks.com.cn`、`res.wx.qq.com`、`starbucks.tmall.com`、`starbucks.m.tmall.com`、`m.app.so.com`、`itunes.apple.com`、`tb.cn`、`www.nestle.com.cn`、`www.kfc.com.cn`、`www.mcdonalds.com.cn` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.starbucks.com.cn` gets a dedicated DIRECT-first selector. Its store, account, menu, mobile-app and privacy page paths follow it. Separate image, embedded privacy, Roastery and app/merchant hosts keep their existing routes, including the member gift link on `tb.cn` and licensed coffee services on `www.nestle.com.cn`. Native-app behavior, sign-in, orders, payment and downloads were not tested.
