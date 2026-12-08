# 哈啰：公开入口分流依据

基线：`1556733af715a47c71b32d90ba8d7d30b1421cac`。新增 `DOMAIN,hellobike.com`，对应 `🚲 哈啰` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [哈啰官网](https://hellobike.com/)：匿名读取同主机 HTTP 200；公开页面列有哈啰 App 与集团业务介绍，App 导流指向另域 `m1.hllinks.com`。HTML 另有 `www.hello-inc.com` 素材和 `hellobike.zhiye.com` 招聘链接。未跟随下载或招聘入口，未加载素材。
- [中国区 App Store](https://apps.apple.com/cn/app/id1165227346)：开发者与官网列出的运营主体对应；App Store 所列隐私链接使用 `m.hellobike.com`，这里只核对链接主机，不据此推断隐私正文或 App 流量。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网裸域上的全部路径随组，包括同主机的 App、集团及其他业务介绍。未确认 `www.hellobike.com` 作为独立入口，该子域与另域隐私、素材、下载和招聘入口均不随组。未下载安装、登录、定位、开锁、叫车、支付或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`www.hellobike.com`、`m.hellobike.com`、`www.hello-inc.com`、`m1.hllinks.com`、`hellobike.zhiye.com`、`www.didiglobal.com`、`www.t3go.cn`、`www.meituan.com`、`www.ctrip.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the bare public website host `hellobike.com` is covered, including all on-host app, corporate and other business pages. The unverified `www` host and off-host privacy, assets, download and careers links retain their routes. Installation, sign-in, location, unlocking bikes, ride hailing, payments and native-app traffic were not tested.
