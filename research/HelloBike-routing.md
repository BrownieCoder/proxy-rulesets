# 哈啰：公开入口分流依据

基线：`1556733af715a47c71b32d90ba8d7d30b1421cac`。新增 `DOMAIN,hellobike.com`，对应 `🚲 哈啰` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [哈啰官网](https://hellobike.com/)：匿名读取同主机 HTTP 200；公开页面列有哈啰 App 与集团业务介绍，App 导流指向另域 `m1.hllinks.com`。HTML 另有 `www.hello-inc.com` 素材和 `hellobike.zhiye.com` 招聘链接。未跟随下载或招聘入口，未加载素材。
- [中国区 App Store](https://apps.apple.com/cn/app/id1165227346)：开发者与官网列出的运营主体对应；App Store 所列隐私链接使用 `m.hellobike.com`，这里只核对链接主机，不据此推断隐私正文或 App 流量。
- [哈啰集团官网](https://www.hello-inc.com/)的公开索引列有集团介绍和多元业务；该主机还为裸域提供素材。另有[哈啰骑行页](https://hellobike.com/hello-bike.html)在裸域展示骑行介绍，并把合作咨询链接指向 `www.wjx.top`。未打开或提交表单。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅 `hellobike.com` 裸域上的全部路径随组，包括同主机的 App、骑行、集团及其他业务介绍。独立集团官网 `www.hello-inc.com` 的页面和素材、合作咨询表单主机 `www.wjx.top`、未确认的 `www.hellobike.com` 以及另域隐私、下载和招聘入口均不随组。未下载安装、登录、定位、开锁、叫车、支付或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`www.hellobike.com`、`m.hellobike.com`、`www.hello-inc.com`、`www.wjx.top`、`m1.hllinks.com`、`hellobike.zhiye.com`、`www.didiglobal.com`、`www.t3go.cn`、`www.meituan.com`、`www.ctrip.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the bare public website host `hellobike.com` is covered, including all on-host app, corporate and other business pages. The separate corporate site and assets on `www.hello-inc.com`, the cooperation inquiry form host `www.wjx.top`, the unverified `www.hellobike.com` host, and off-host privacy, download and careers links retain their routes. Installation, sign-in, location, unlocking bikes, ride hailing, payments and native-app traffic were not tested.
