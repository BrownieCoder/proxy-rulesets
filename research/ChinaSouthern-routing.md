# 中国南方航空：公开入口分流依据

基线：`ea5204c55c3b437bde78cf895b297058324f25bb`。新增 `DOMAIN,www.csair.com` → `✈️ 中国南方航空`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id460310138)：南方航空，开发者 China Southern Airlines Company Limited；商店开发者网站实际为 [另域手机站](https://m.csair.com/touch/com.csair.mbp.index/index.html)，匿名 GET HTTP 200、静态壳声明 `api.map.baidu.com`、`g.alicdn.com`、`o.alicdn.com`；[商店隐私入口](https://www.csair.com/mcms/mcmsNewSite/zh/cn/build/index.html?page=yinsitiaokuan) 返回 HTTP 200 静态壳，未获得政策正文。
- [南航官方可读隐私通知](https://www.csair.com/newh5/cn/tourguide/booking/orders/static/privacy_healthy/index.shtml) 匿名 GET HTTP 200、正文明确 `www.csair.com` 和南方航空 App 的关联；[官方移动服务 FAQ](https://www.csair.com/cn/tourguide/faq/mobile-service/mobile_platform.shtml) GET HTTP 200，区分 App 与 `m.csair.com` 移动网站。
- 2026-12-23 匿名 GET [官网](https://www.csair.com/) 与 `https://csair.com/` 根页均 HTTP 200、无 Location、响应内容相同，存在客户端 location 选择逻辑；未执行，不确认实际导航。[官网公开首页](https://www.csair.com/cn/) GET HTTP 200，公开导航声明 `b2c.csair.com`、`extra.csair.com`、`trip.csair.com`、`skypearl.csair.com`、`btrip.csair.com`、`feedback.csair.com`、`icc.csair.com` 等业务入口，未访问该等业务链接或提交表单。 [官方明珠 FAQ](https://www.csair.com/cn/tourguide/faq/club/1aa5klt5qsoib.shtml) GET HTTP 200，支持明珠会员域名归属。

- 2026-12-23 再次匿名 GET [南航官网公开首页](https://www.csair.com/cn/) HTTP 200、无 Location，实际静态 href 包含机票预约 `subscribe.csair.com`、酒店 `hotel.csair.com`、签证 `visa.csair.com`、移动端介绍中的 `itunes.apple.com`（App Store 链接 id460310138，与上述商店条目一致）。仅核对公开链接，未访问四个目标主机或相关业务/下载功能。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官方精确主机全部路径随组，包括语言、地区及可能存在的账户、航班和航空业务入口。裸域 `csair.com` HTTPS 根页与 www 均返回 HTTP 200、无 Location，未执行客户端跳转逻辑，裸域仍走原路由。另域手机站、预订/登录、服务大厅、假期、明珠会员、商旅、反馈、客服、共享地图/CDN 独立匹配，`api.map.baidu.com` 仍走百度地图。仅查看公开页面与静态声明，未执行脚本、加载资源、登录、查航班、订票、值机、支付、下载或实测原生流量，不保证航空业务或地区功能可用。 另域机票预约、酒店、签证与 App Store 入口保持独立匹配，`itunes.apple.com` 仍走 Apple；仅核对公开 href，未进入预约、酒店、签证或下载流程。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`csair.com`、`m.csair.com`、`b2c.csair.com`、`extra.csair.com`、`trip.csair.com`、`skypearl.csair.com`、`btrip.csair.com`、`feedback.csair.com`、`icc.csair.com`、`api.map.baidu.com`、`g.alicdn.com`、`o.alicdn.com`、`subscribe.csair.com`、`hotel.csair.com`、`visa.csair.com`、`itunes.apple.com`。裸域来自独立 HTTPS 根页观测；手机站及地图/CDN 来自商店开发者链接及其静态标签；其余业务域来自公开官网导航及明珠 FAQ。`api.map.baidu.com` 基线保持百度地图，其余对照保持 ChinaMax。 新增四域来自南航官网实际公开链接，前三域保持 ChinaMax，`itunes.apple.com` 保持 Apple。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only the official `www.csair.com` host is covered across all paths and locales. The bare and www HTTPS roots returned HTTP 200 without Location; client-side navigation was not executed. Separate mobile, booking/login, ancillary-service, holiday, loyalty, business travel, feedback, customer-service, shared map and CDN hosts retain their routes; `api.map.baidu.com` stays on Baidu Map. Public pages and static declarations only; no scripts, resources, sign-in, flight searches, booking, check-in, payment, downloads or native traffic tested.

Separate ticket-reservation, hotel, visa and App Store links retain their existing routes; `itunes.apple.com` remains Apple. Only public hrefs were inspected; no reservation, hotel, visa or download flow was visited.
