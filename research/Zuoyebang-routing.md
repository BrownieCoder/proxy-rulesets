# 作业帮：公开入口分流依据

基线：`e480e0b8343ba707bbf14f81a635efe2944a01f9`。新增 `DOMAIN,www.zybang.com`，对应 `📚 作业帮` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [作业帮官网](https://www.zybang.com/)：匿名读取同主机 HTTP 200；官网展示作业帮 App 下载介绍及其他产品或公司栏目，HTML 引用 `app-version.cdnjtzy.com`、`plat-h5.cdnjtzy.com`。未加载素材或下载安装。
- [中国区 App Store](https://apps.apple.com/cn/app/id803781859)：确认作业帮 App；所列开发者网站为另一主机 `www.zuoyebang.com.cn`，所列隐私政策为 `base-vue.zuoyebang.com`，产品介绍中的会员链接使用 `gth5.zuoyebang.com`。均不纳入。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，包括同主机的作业帮 App 介绍、企业信息和其他产品页面。App Store 所列另域开发者网站、隐私政策、会员协议及另域产品和素材不随组。未下载安装、登录、拍照搜题、上课、订阅、支付或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`zybang.com`、`m.zybang.com`、`www.zuoyebang.com.cn`、`base-vue.zuoyebang.com`、`gth5.zuoyebang.com`、`qb.zuoyebang.com`、`xfe.cdnjtzy.com`、`app-version.cdnjtzy.com`、`plat-h5.cdnjtzy.com`、`www.icourse163.org`、`www.dedao.cn` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the verified public website host `www.zybang.com` is covered, including its on-host app, company and other product pages. The separate App Store developer site, privacy and membership pages, and off-host product or asset links retain their routes. Installation, sign-in, homework search, classes, subscriptions, payments and native-app traffic were not tested.
