# T3 出行：公开入口分流依据

基线：`e00803edeeedeeb4d72ebd503dfcb7c215ec0982`。新增 `DOMAIN,www.t3go.cn`，对应 `🚕 T3 出行` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1460554848)：确认 T3 出行 App；开发者网站使用 `www.t3go.cn`，所列隐私政策使用另域 `static.t3go.cn`。
- [T3 出行官网](https://www.t3go.cn/index.html)：一次匿名直接读取返回同主机 HTTP 200 和 T3 出行标题，HTML 引用 `tx-t3propublic.t3go.cn` 的图片与脚本，未加载。另一读取环境遇到安全验证，未尝试绕过。

- [T3 出行运营商招募](https://t3go.cn/partner-recruitment.html)：运营商招募页位于 `t3go.cn`，所列报名链接指向 `shanghu.t3go.cn`；均不同于 `www.t3go.cn` 上的司机招募页，未提交信息。

官方资料与匿名观察支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅官网主机的全部路径随组，包括同主机企业用车、司机招募和计价页面。裸域运营商招募、另域报名和隐私政策、素材及其他出行平台不随组。未下载安装，未实测定位、叫车、登录、付款或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`t3go.cn`、`static.t3go.cn`、`tx-t3propublic.t3go.cn`、`shanghu.t3go.cn`、`www.didiglobal.com`、`map.baidu.com`、`www.amap.com`、`www.meituan.com`、`www.ctrip.com`、`m.ly.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.t3go.cn` gets a DIRECT-first selector. All paths on that host follow it, including same-host business travel, driver recruitment and fare pages. Operator recruitment on the bare domain and its separate signup host `shanghu.t3go.cn`, as well as separate privacy, asset and other transport hosts, retain their current routes. Downloads, positioning, ride requests, sign-in, payments and native-app traffic were not tested.
