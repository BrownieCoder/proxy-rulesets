# 财新：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.caixin.com` → `📰 财新`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id356023612)：财新。开发者网站声明 `http://www.caixin.com/`，匿名 GET 首跳 HTTP 301 至同主机 HTTPS；商店另列 `http://corp.caixin.com/priv-ios/`，对应的 [HTTPS 政策页面](https://corp.caixin.com/priv-ios/) 匿名 GET HTTP 200，标题为财新网隐私权声明，可见财新与 APP 字样。
- 2026-12-28 匿名 GET [财新官网](https://www.caixin.com/) HTTP 200、无 Location，标题为「财新网」。`https://caixin.com/` 返回 HTTP 301 至 `http://www.caixin.com/`，仅记录首跳。
- 官网首页静态 href/src 声明 `corp.caixin.com`、`m.caixin.com`、`m.corp.caixin.com`、`m.nei.caixin.com`、`mobile.caixin.com`、`download.caixin.com`、`finance.caixin.com`、`economy.caixin.com`、`stock.caixin.com`、`blog.caixin.com`、`en.caixin.com`、`weekly.caixin.com`、`user.caixin.com`、`mall.caixin.com`、`img.caixin.com`、`files.caixin.com`、`cxdata.caixin.com`、`entities.caixin.com`、`www.caixinglobal.com`、`caixindata.com`。只读取公开 HTML 和上述明确观测的状态，不执行脚本、不请求静态资源，不进入链接内的业务流程。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确主机 `www.caixin.com` 的全部路径随组，包括同主机资讯导航以及可能存在的订阅、会员和付费文章路径，并非原生 App 专属。裸域 `caixin.com` 首跳保持原策略，重定向至 www 后才进入本组。另域移动版、机构和政策、应用下载、专业频道、博客、英文站、订阅、账号、商城、图片、文件及数据服务入口保持独立匹配。`www.caixinglobal.com`、`caixindata.com` 仍走 Final。未登录、进入具体业务、订阅、下单、支付、下载或实测原生流量，不保证内容或服务可用。 仅同主机内容随组；另域网关和社交脚本独立匹配，广告主机 dup.baidustatic.com 仍由 Privacy 拒绝。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [财新官网](https://www.caixin.com/)。官网静态配置声明 `gateway.caixin.com/api/extapi/homeInterface.jsp`，脚本标签另列 tjs.sjs.sinajs.cn、dup.baidustatic.com。未访问接口、执行脚本或进入订阅流程。

新增排除对照（3 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`gateway.caixin.com`、`tjs.sjs.sinajs.cn`。
- `Privacy → REJECT`：`dup.baidustatic.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`caixin.com`、`corp.caixin.com`、`m.caixin.com`、`m.corp.caixin.com`、`m.nei.caixin.com`、`mobile.caixin.com`、`download.caixin.com`、`finance.caixin.com`、`economy.caixin.com`、`stock.caixin.com`、`blog.caixin.com`、`en.caixin.com`、`weekly.caixin.com`、`user.caixin.com`、`mall.caixin.com`、`img.caixin.com`、`files.caixin.com`、`cxdata.caixin.com`、`entities.caixin.com`。
- `MATCH → 🧭 Final`：`www.caixinglobal.com`、`caixindata.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact public host `www.caixin.com` and all its paths are covered, including news navigation and possible subscription, membership and paywalled-article paths; it is not App-exclusive. The bare host retains its route before redirecting to www. Separate mobile, corporate and policy, download, specialist channel, blog, English-language, subscription, account, mall, image, file and data hosts keep their existing routes. `www.caixinglobal.com` and `caixindata.com` remain Final. No sign-in, business transactions, subscriptions, orders, payments, downloads or native App traffic were tested. On-host content matches this group. The separate gateway and social script host match independently, and Privacy still rejects the advertising host dup.baidustatic.com. No API, scripts or subscription flows were used. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
