# 东方财富：公开入口分流依据

基线：`1556733af715a47c71b32d90ba8d7d30b1421cac`。新增 `DOMAIN,www.eastmoney.com`，对应 `📈 东方财富` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [东方财富网](https://www.eastmoney.com/)：匿名读取同主机 HTTP 200；公开门户列有东方财富 App 的移动版入口。页面还链接另域的 App 入口、登录、行情和股吧，未跟随这些入口或下载。
- [中国区 App Store](https://apps.apple.com/cn/app/id423525686)：确认东方财富 App；开发者网站为另域 `www.18.com.cn`，开发者隐私链接为 `emuserh5.eastmoney.com`，两者均不纳入。
- [东方财富网隐私保护](https://about.eastmoney.com/home/conceal)：该另域公开说明关联东方财富 App 与东方财富网；它与 App Store 所列隐私链接不是同一主机。
- [东方财富公开门户导航](https://www.eastmoney.com/index.html)将证券交易、开户和基金交易分别链接到 `jywg.18.cn`、`zqhd.18.cn` 和 `trade.1234567.com.cn`。仅核对公开链接，未进入交易或开户页面。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

门户主机全部路径随组，包括同主机上的公开内容和 App 导航页面请求。App Store 所列另域开发者站和隐私页，以及另域登录、行情、股吧、基金、期货、开户、交易与下载入口不随组。未下载安装、登录、开户、查实时行情、交易或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`eastmoney.com`、`www.18.com.cn`、`emuserh5.eastmoney.com`、`about.eastmoney.com`、`quote.eastmoney.com`、`guba.eastmoney.com`、`i.eastmoney.com`、`fund.eastmoney.com`、`acttg.eastmoney.com`、`jywg.18.cn`、`zqhd.18.cn`、`trade.1234567.com.cn`、`qs.dfcfw.com`、`marketing.dfcfs.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public portal host `www.eastmoney.com` is covered, including its on-host public content and app navigation. The separate App Store developer and privacy hosts, along with off-host sign-in, quotes, community, fund, futures and download destinations, retain their routes. The separate securities trading (`jywg.18.cn`), account opening (`zqhd.18.cn`) and fund trading (`trade.1234567.com.cn`) links keep their original routes. Installation, sign-in, account opening, live quotes, trading and native-app traffic were not tested.
