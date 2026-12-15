# 腾讯动漫：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,ac.qq.com` → `📚 腾讯动漫`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id569387346)：该腾讯动漫条目所列开发者网站为 `ac.qq.com`，另域隐私入口为 `m.ac.qq.com`，描述也列出另域会员服务。
- [腾讯动漫官网](https://ac.qq.com/)：匿名 HTTP 200，公开 HTML 声明 `actencent.qq.com`、`gtimgcdn.ac.qq.com`、`manhua.acimg.cn`、`v.qq.com` 等别域引用。没有加载素材、视频或会员入口。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括同主机内容及会员介绍。别域漫画素材、视频、会员入口和隐私声明保持原路由，不覆盖整个腾讯域名体系。未加载图文资源、登录、阅读、付费、下载或测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`m.ac.qq.com`、`mobile.ac.qq.com`、`actencent.qq.com`、`gtimgcdn.ac.qq.com`、`manhua.acimg.cn`、`v.qq.com`、`film.qq.com`、`privacy.qq.com`、`y.qq.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `ac.qq.com` and its paths are covered, including any on-host product or membership pages. Separate images, videos, membership and privacy hosts keep their routes. This does not cover all Tencent domains. Reading, sign-in, purchases, downloads and native traffic were not tested.
