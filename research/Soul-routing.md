# Soul：公开入口分流依据

基线：`e480e0b8343ba707bbf14f81a635efe2944a01f9`。新增 `DOMAIN,www.soulapp.cn`，对应 `💬 Soul` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1032287195)：开发者网站为 `www.soulapp.cn`，所列隐私政策和产品说明中的订阅协议使用另域 `app.soulapp.cn`。
- [Soul 官网](https://www.soulapp.cn/)：匿名读取同主机 HTTP 200；页面介绍 Soul App 并指向国区 App Store。HTML 引用 `china-img.soulapp.cn` 的素材和 `s1-cdn.soulapp.cn` 的脚本，并链接 `home.soulapp.cn` 的 PC 介绍；其中 `official-cdn.soulapp.cn` 只是 DNS 预解析声明。未加载资源、下载或访问 PC 入口。
- [Soul 关于我们](https://www.soulapp.cn/about)：同主机公开页面确认运营主体与 Soul App 的关联。
- [Soul 官方招聘页](https://www.soulapp.cn/career)：招聘介绍在 `www.soulapp.cn`；页面的招聘入口指向 `soulapp.jobs.feishu.cn`，只核对链接，未访问或登录。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，包括同主机的公司、招聘及产品介绍。另域飞书招聘入口 `soulapp.jobs.feishu.cn`、PC 介绍、隐私政策、订阅协议、图片和脚本不随组；未核实客户端的聊天、登录或接口主机。未下载安装、登录、聊天、付款或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`soulapp.cn`、`app.soulapp.cn`、`home.soulapp.cn`、`china-img.soulapp.cn`、`s1-cdn.soulapp.cn`、`official-cdn.soulapp.cn`、`themis.soulapp.cn`、`soulapp.jobs.feishu.cn`、`www.lofter.com`、`weibo.com`、`weixin.qq.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the official website host `www.soulapp.cn` is covered, including its on-host company, careers and product pages. The off-host Feishu careers entry at `soulapp.jobs.feishu.cn` and separate PC information, privacy, subscription and asset hosts retain their routes. Installers, sign-in, chat, payments and native-app traffic were not tested.
