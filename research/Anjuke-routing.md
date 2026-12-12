# 安居客：公开入口分流依据

基线：`5e3a67b6bb6c3774b4ca15ab174f11c1b0a8f361`。新增 `DOMAIN,www.anjuke.com` → `🏠 安居客`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id415606289)：此条目为安居客；开发者网站链接指向 `pages.anjuke.com`，隐私入口使用 `m.anjuke.com`，两者均不随本策略组。
- [安居客公开门户](https://www.anjuke.com/)：公开网页索引呈全国城市目录，包含上海、北京等另域链接；本次匿名请求首页实际返回 HTTP 302 到 `shanghai.anjuke.com`，未将目录索引当成直连结果，也不跟随访问房源。
- [安居客帮助中心](https://www.anjuke.com/helpcenter?from=seo)：匿名直接读取 HTTP 200 的帮助中心页面壳和导航；页面引用 `pages.anjukestatic.com` 脚本和样式，未加载资源或访问客服、表单。

- [安居客全国门户](https://www.anjuke.com/)的公开网页索引把在线客服指向 `anquan-security.anjuke.com`；仅核对链接，没有打开客服或发送消息。

证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

仅 `www.anjuke.com` 的全部路径随组，包括官网起始请求与同主机帮助中心。匿名请求首页实测跳至上海城市站，跳转后另域请求、其他城市房源、移动站、商店开发者链接和静态资源不随组。未验证隐私正文、登录、定位、看房预约、交易、下载或原生 App 流量。门户索引所列另域在线客服 `anquan-security.anjuke.com` 保留原路由；与同主机帮助中心分别匹配。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由官网引用）：`anjuke.com`、`shanghai.anjuke.com`、`beijing.anjuke.com`、`m.anjuke.com`、`mobile.anjuke.com`、`pages.anjuke.com`、`pages.anjukestatic.com`、`bj.fang.anjuke.com`、`bj.zu.anjuke.com`、`about.anjuke.com`、`biz.anjuke.com`、`www.58.com`、`anquan-security.anjuke.com`。另检查目标子域、相似标签及伪装后缀。

对照当前离线快照，`anquan-security.anjuke.com`在新增规则前后均为 `ChinaMax → 🇨🇳 China-Global`。

## English scope

Only `www.anjuke.com` and all its paths are covered, including the portal request and the same-host help centre. Our anonymous homepage request redirected to the Shanghai city host, which retains a separate route, as do other city sites, the mobile site, the App Store developer and privacy destinations, and off-host assets. No account, location, appointment, transaction, download or native-app traffic was tested.

The portal's off-host online support at `anquan-security.anjuke.com` retains its route, independently of the on-host help centre.
