# 全民K歌：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,kg.qq.com` → `🎤 全民K歌`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id910513149)：全民K歌国区条目正文列出同主机用户协议；所列隐私入口另在 `y.qq.com`，并非官网开发者直链。
- [全民K歌官网](https://kg.qq.com/)：匿名读取 HTTP 200 的公开官网入口。
- [全民K歌用户协议](https://kg.qq.com/html/contest/guide.html)：公开同主机协议列出 `www.qq.com`、`zc.qq.com`、`weixin.qq.com`、`c.y.qq.com` 等另域，仅核对链接。

- [全民K歌官网](https://kg.qq.com/)的公开 HTML 在 `data-lazyload` 属性中声明 `gdc.kg.qq.com` 图片，未请求图片。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅 `kg.qq.com` 的全路径随组，包括产品和同主机协议页面。另域的 QQ、微信、音乐相关站点不随组。未加载音频、录唱、登录、付费、下载或验证原生 App 流量。官网 HTML 声明的另域图片 `gdc.kg.qq.com` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`y.qq.com`、`c.y.qq.com`、`www.qq.com`、`zc.qq.com`、`weixin.qq.com`、`www.kugou.com`、`gdc.kg.qq.com`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`gdc.kg.qq.com` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `kg.qq.com` and its paths, including public product and on-host agreement pages, are covered. Off-host QQ, WeChat and music services retain their routes. Recording, playback, sign-in, purchases, downloads and native traffic were not tested.

The off-host images declared in the homepage HTML on `gdc.kg.qq.com` retain their existing route.
