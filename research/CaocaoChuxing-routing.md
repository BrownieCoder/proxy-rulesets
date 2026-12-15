# 曹操出行：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.caocao.com.cn` → `🚕 曹操出行`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1034208598)：曹操出行乘客 App 的开发者网站为旧主机 `www.caocaokeji.cn`，所列隐私入口在 `mobile.caocaokeji.cn`。
- [曹操出行官网](https://www.caocao.com.cn/)：旧主机匿名返回 301 至此；新官网匿名 HTTP 200，静态页面有曹操出行 App 介绍，并声明另域企业、集团及素材引用，未点击业务或下载。

- [曹操出行官网](https://www.caocao.com.cn/)的公开导航将 ToA 生态链接指向 `mcp.caocaokeji.cn`；未访问目的地，也未验证或推断接口能力。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅新官网主机的全部路径随组，包括同主机公司、网约车与 RoboX 等介绍；旧站首跳及另域 App 政策、企业服务、集团和素材独立匹配。没有扫码、登录、定位、叫车、支付、下载或实测原生 App 流量。官网技术介绍随组；另域 ToA 导航目的地 `mcp.caocaokeji.cn` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`caocao.com.cn`、`www.caocaokeji.cn`、`mobile.caocaokeji.cn`、`cdncc-frontend.caocaokeji.cn`、`ccimgs.oss.aliyuncs.com`、`web.vipcaocao.com`、`www.geelytravel.com`、`ir.caocao.com.cn`、`www.caocaoglobal.com`、`mcp.caocaokeji.cn`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`mcp.caocaokeji.cn` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `www.caocao.com.cn` and its paths are covered, including on-host corporate, ride-hailing and RoboX information. The initial old-host request and separate privacy, business, group and asset hosts retain their routes. QR-code scanning, sign-in, location, rides, payments, downloads and native traffic were not tested.

On-host technology information is covered; the separate ToA navigation destination `mcp.caocaokeji.cn` keeps its route.
