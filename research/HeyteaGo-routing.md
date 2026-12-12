# 喜茶官网：公开入口分流依据

基线：`5e3a67b6bb6c3774b4ca15ab174f11c1b0a8f361`。新增 `DOMAIN,www.heytea.com` → `🍵 喜茶官网`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1412534170)：该条目为喜茶GO，开发者展示为 HEYTEA，未列 `www` 为开发者网站；该商店所列隐私政策由另域 `go.cdn.heytea.com` 提供。
- [喜茶品牌官网](https://www.heytea.com/)：公开匿名请求 HTTP 200，读取到品牌静态 HTML 壳和指向 `www-cos-cdn.heytea.com` 的字体、标志引用；没有渲染脚本或加载资源。裸域 `heytea.com` 返回至 `www` 的 HTTP 301。公开索引有海外门店内容，不按地区或路径拆分。
- [喜茶公开隐私政策 HTML](https://static.heytea.com/taro_trial/v1/html/html_20251113_363226.html)：另域公开政策用于核对喜茶 App / 小程序关系；它不是中国区 App Store 所列的链接，两个政策主机均不纳入本规则。

- [喜茶GO 中国区 App Store](https://apps.apple.com/cn/app/id1412534170)将 App 的点单和配送能力与品牌官网区分；规则目标的显示名只对应已纳入的官网请求。

证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

仅喜茶品牌官网主机全部路径随组；同主机的品牌和海外门店页面也随组，并非中国区专属。裸域、另域素材、隐私政策、账号请求不随组。匿名访问仅核实官网静态 HTML 壳和资源引用，未渲染页面，未定位、点单、支付、登录、下载或实测原生 App 流量。策略组以「喜茶官网」为名，仅反映品牌网站，不是喜茶GO App 或小程序的点单分流。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由官网引用）：`heytea.com`、`go.cdn.heytea.com`、`www-cos-cdn.heytea.com`、`static.heytea.com`、`static-cos-cashier.heytea.com`、`account.heytea.com`、`apps.apple.com`、`www.starbucks.com.cn`、`www.luckincoffee.com`。另检查目标子域、相似标签及伪装后缀。

## English scope

Only the HEYTEA brand website `www.heytea.com` is covered, including any on-host international store pages. This is not the HEYTEA GO ordering endpoint. The bare domain and separate asset, privacy and account hosts retain their routes. Only the public HTML shell and its references were inspected; rendering, ordering, payment, location, sign-in, downloads and native-app traffic were not tested.

The selector is labelled HEYTEA Official Website; it is not a selector for HEYTEA GO app or mini-program ordering.
