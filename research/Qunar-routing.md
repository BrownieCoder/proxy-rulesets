# 去哪儿旅行：公开入口分流依据

基线：`890048c57acf673839e8f20175f9cd9686a27569`。新增 `DOMAIN,www.qunar.com`，对应 `✈️ 去哪儿旅行` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [去哪儿官网](https://www.qunar.com/)：匿名读取返回同主机的网页壳和去哪儿网标题；未验证渲染后的业务功能。
- [中国区 App Store](https://apps.apple.com/cn/app/id395096736)：确认去哪儿旅行客户端和北京趣拿发行方；隐私政策链接为 `www.qunar.com`，开发者网站是另域 `touch.qunar.com`。
- [去哪儿隐私政策](https://www.qunar.com/site/zh/Privacy_6.shtml)：同主机公开政策区分网站与 App；页面另有登录和业务子站入口。
- [去哪儿常见问题](https://www.qunar.com/site/zh/Question_7.shtml)：同主机公开说明链接到 `user.qunar.com`、`flight.qunar.com`、`hotel.qunar.com` 等独立业务主机；不据此承诺当前交易能力。 导航还链接汽车票 `bus.qunar.com`、攻略 `travelnews.qunar.com`，攻略库与创作者平台链接到 `travel.qunar.com`；这些另域不随组。

证据支持公开主机的服务归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机全部路径（含隐私政策和帮助说明）均随组。移动站、机票、酒店、火车、度假、订单和素材的其他主机不另纳入。未验证安装、登录、价格查询、预订、订单或支付链路。 规则按主机匹配，不按 URL 路径或进程匹配；若跳转到不同主机，按新主机独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项在安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`qunar.com`、`touch.qunar.com`、`user.qunar.com`、`flight.qunar.com`、`hotel.qunar.com`、`train.qunar.com`、`dujia.qunar.com`、`piao.qunar.com`、`tuan.qunar.com`、`bus.qunar.com`、`travelnews.qunar.com`、`travel.qunar.com`、`help.qunar.com`、`qimgs.qunarzz.com`、`source.qunarzz.com`、`www.ctrip.com`、`www.12306.cn` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the Qunar web portal hostname `www.qunar.com` gets this DIRECT-first selector. Every path on it follows the selector; separate mobile, search, booking, account, and asset hosts are not included. The native app, bookings, and payments were not tested.

The coach-ticket and travel-guide links on the FAQ page use `bus.qunar.com`, `travelnews.qunar.com`, and `travel.qunar.com`; those hosts keep their existing routes.
