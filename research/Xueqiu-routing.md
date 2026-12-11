# 雪球：公开入口分流依据

基线：`7e11c4b4d3e6ecba44640e2a66ad1c2431fe6b26`。新增 `DOMAIN,www.xueqiu.com` → `📊 雪球`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id492180369)：确认雪球 App，所列开发者网站及隐私链接使用裸域 `xueqiu.com`。匿名访问裸域首页时，HTTP 301 指向 `www.xueqiu.com`；两个主机分别匹配。 商店所列隐私入口的公开索引也落在 `www.xueqiu.com`；该同主机后续请求随组。
- [雪球服务协议](https://xueqiu.com/about/terms)：公开索引中的协议将 `www.xueqiu.com` 列为官方网站。该证据不代表完整原生客户端流量。
- [雪球官网](https://www.xueqiu.com/)：公开网页索引有雪球 App 介绍并列出 `xqimg.imedao.com` 图片。实际匿名直连 `www` 返回 HTTP 567，未验证页面正文或互动；未尝试绕过，未加载图片。

- [雪球常见问题](https://xueqiu.com/about/faq)列出 `www.danjuanfunds.com` 和 `www.danjuanapp.com` 为基金平台官网；[基金销售平台隐私政策](https://danjuanfunds.com/app/article-detail/1213.html)使用裸域 `danjuanfunds.com`。仅核对公开文档，未访问账户或交易。

以上证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

仅 `www.xueqiu.com` 的全部路径随组，包括商店隐私链接落到该主机上的请求。裸域起始请求、其他子域、另域图片和其他财经服务不随组。同主机与另域请求独立匹配；未验证账号、行情或交易功能，也未实测登录、开户、交易、下载或原生 App 流量。雪球官网不包含另域基金平台；`www.danjuanfunds.com`、`www.danjuanapp.com` 和 `danjuanfunds.com` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求分别匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（不等同于当前网页实际引用）：`xueqiu.com`、`xqimg.imedao.com`、`api.xueqiu.com`、`stock.xueqiu.com`、`fd.xueqiu.com`、`danjuanapp.com`、`www.eastmoney.com`、`quote.eastmoney.com`、`apps.apple.com`、`www.10jqka.com.cn`、`www.danjuanfunds.com`、`www.danjuanapp.com`、`danjuanfunds.com`。另核对目标的子域、相似标签及伪装后缀。

按上述基线做离线域名首匹配，`www.danjuanfunds.com`、`www.danjuanapp.com`、`danjuanfunds.com`在加入本规则前后均为 `ChinaMax → 🇨🇳 China-Global`。

## English scope

Only `www.xueqiu.com` and all its paths are covered, including the App Store privacy request once it reaches that host. The initial bare-domain request, other subdomains, off-host images and other financial services retain their routes. Account, quotes and trading functions were not verified; sign-in, account opening, transactions, downloads and native-app traffic were not tested.

The separate fund platform hosts `www.danjuanfunds.com`, `www.danjuanapp.com` and `danjuanfunds.com` retain their existing routes.
