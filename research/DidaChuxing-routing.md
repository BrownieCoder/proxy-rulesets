# 嘀嗒出行：公开入口分流依据

基线：`7e11c4b4d3e6ecba44640e2a66ad1c2431fe6b26`。新增 `DOMAIN,www.didachuxing.com` → `🚗 嘀嗒出行`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [嘀嗒出行官网](https://www.didachuxing.com/)：匿名读取同主机 HTTP 200。裸域返回至 `www` 的 HTTP 301；首页公开 HTML 引用 `static.didapinche.com` 和 `web-static.didachuxing.com` 资源，未加载资源。
- [中国区 App Store](https://apps.apple.com/cn/app/id921478733)：确认嘀嗒出行 App，开发者与官网列示的运营主体相符，所列隐私入口为 `www.didachuxing.com`，不称其为开发者网站。
- [App Store 所列隐私入口](https://www.didachuxing.com/privacy.html)：该同主机起始请求返回 HTTP 302 到 `www.didapinche.com`，再由 HTTP 301 到 `web.didachuxing.com`。后两段是另域请求，不由本规则匹配；未验证政策正文或客户端行为。

- [公告及通函](https://www.didachuxing.com/ir/sc/ir_ann.php)和[财务报告](https://www.didachuxing.com/ir/sc/ir_report.php)页面的公开链接指向 `manager.wisdomir.com`。只核对索引页链接，未打开或下载文件。

以上证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括同主机的公司、业务、招聘、投资者关系和隐私入口。裸域及另域政策、素材和其他出行平台不随组。未登录、发布或接单、定位、付款、下载或实测原生 App 流量。投资者关系的公告与财务报告索引在官网；另域文件主机 `manager.wisdomir.com` 保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求分别匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（不等同于当前网页实际引用）：`didachuxing.com`、`web.didachuxing.com`、`web-static.didachuxing.com`、`static.didapinche.com`、`www.didapinche.com`、`www.didiglobal.com`、`www.t3go.cn`、`hellobike.com`、`www.amap.com`、`www.meituan.com`、`manager.wisdomir.com`。另核对目标的子域、相似标签及伪装后缀。

按上述基线做离线域名首匹配，`manager.wisdomir.com`在加入本规则前后均为 `MATCH → 🧭 Final`。

## English scope

Only `www.didachuxing.com` is covered, including any company, business, careers, investor relations and privacy entry paths on that host. The bare domain, separate policy and asset hosts, and other transport services retain their routes. Sign-in, rides, location, payment, downloads and native-app traffic were not tested.

The investor-relations announcement and financial-report indexes are on the covered host; files on `manager.wisdomir.com` retain their existing route.
