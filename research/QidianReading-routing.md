# 起点读书：公开入口分流依据

基线：`7e11c4b4d3e6ecba44640e2a66ad1c2431fe6b26`。新增 `DOMAIN,www.qidian.com` → `📖 起点读书`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id534174796)：产品介绍将起点读书确认为起点中文网官方移动端；商店所列隐私与会员协议分别使用另域 `acts.qidian.com` 与 `ataru.qidian.com`。
- [起点读书隐私政策](https://acts.qidian.com/pact/qd_pact.html)：另域公开政策列明起点读书 App、起点中文网网站及小程序的服务关系；不代表这些主机或功能都随组。
- [起点中文网](https://www.qidian.com/)：公开网页索引支持官网归属；本次匿名直接请求仅返回 HTTP 202，未见跳转或可读正文，没有尝试绕过。未验证首页资源、账号或阅读功能。
- [起点读书用户服务协议](https://acts.qidian.com/pact/user_pact.html)：公开协议同时列明起点读书 App 和 `www.qidian.com`；协议所在主机不随组。

- [起点读书客户端协议](https://c.qidian.com/agreement.htm)在 `c.qidian.com`，该主机的[首页](https://c.qidian.com/)会跳转到 `www.yuewen.com`；[阅文产品页](https://www.yuewen.com/app/?type=appqd)和协议都是官网之外的独立主机请求。

以上证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

官网主机全部路径随组；同主机若有阅读、账号或付费路径，也不能按路径排除。另域隐私、会员协议及其他主机保留原路由。匿名直连首页仅返回 HTTP 202，未获得可读正文；未尝试绕过，未测试登录、阅读、付费、下载或原生 App 流量。客户端协议 `c.qidian.com` 和阅文产品页 `www.yuewen.com` 各自保留原路由，不随起点中文网官网组。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求分别匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（不等同于当前网页实际引用）：`qidian.com`、`m.qidian.com`、`acts.qidian.com`、`ataru.qidian.com`、`passport.qidian.com`、`pay.qidian.com`、`img1.qidian.com`、`bookcover.yuewen.com`、`qdfepccdn.yuewen.com`、`www.qdmm.com`、`www.yuewen.com`、`hm.baidu.com`、`c.qidian.com`。另核对目标的子域、相似标签及伪装后缀。

按上述基线做离线域名首匹配，`c.qidian.com`在加入本规则前后均为 `ChinaMax → 🇨🇳 China-Global`；`www.yuewen.com` 也复算为同一路由。

## English scope

Only `www.qidian.com` is covered. All paths on that host are in scope, including any same-host reading, account or payment paths. Separate privacy, membership and other hosts retain their routes. The anonymous direct homepage response was HTTP 202 with no readable page content. Sign-in, reading, payments, downloads and native-app traffic were not tested.

The client agreement on `c.qidian.com` and the Yuewen product page on `www.yuewen.com` retain their separate routes.
