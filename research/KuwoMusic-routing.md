# 酷我音乐：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.kuwo.cn` → `🎵 酷我音乐`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id588673713)：本条目为酷我音乐普通版，不是纯净版或 Mac 版。所列隐私主机为 `m.kuwo.cn`，产品说明另列 `vip1.kuwo.cn` 协议。
- [酷我官网公开说明](https://www.kuwo.cn/static/page/customer/customerservice.html)：公开索引的同主机产品说明区分酷我网页与客户端，支持官网归属。匿名 HTTP 首页返回指向 HTTPS 同主机的 301；HTTPS 首页与该说明本轮 TLS 握手超时，未得到直接正文。

- [酷我注册协议](https://i.kuwo.cn/US/docs/SignDocMobile.htm)在另域 `i.kuwo.cn`，公开协议同时提到官网与音乐盒，未进行注册或登录。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组；商店的另域隐私、订阅协议及其他音乐平台独立匹配。匿名 HTTPS 请求本轮 TLS 握手超时，归属依据是同主机公开索引与国区商店；未播放、登录、付费、下载或验证原生流量。另域注册协议 `i.kuwo.cn` 保留原路由，不随酷我官网组。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`kuwo.cn`、`m.kuwo.cn`、`vip1.kuwo.cn`、`y.qq.com`、`www.kugou.com`、`music.163.com`、`i.kuwo.cn`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`i.kuwo.cn` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only the website host `www.kuwo.cn` and its paths are covered. Separate privacy and membership hosts and other music services retain their routes. This anonymous HTTPS check timed out during TLS; indexed official documentation and the store establish the association, not functional access. Playback, sign-in, purchases, downloads and native traffic were not tested.

The registration agreement on `i.kuwo.cn` retains its existing route outside the Kuwo website selector.
