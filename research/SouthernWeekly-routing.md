# 南方周末：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.infzm.com` → `🗞️ 南方周末`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id333953812)：南方周末。开发者网站声明 `http://www.infzm.com`，匿名 GET HTTP 301 至同主机 HTTPS；[同主机公开隐私政策](https://www.infzm.com/help/privacy_policy.html) HTTPS GET HTTP 200，标题为「南周APP隐私政策」，正文明确南方周末。
- 2026-12-28 匿名 GET [南方周末官网](https://www.infzm.com/) HTTP 200、无 Location，标题为「南方周末」。首页公开 href 将裸域 `infzm.com` 标为南周品牌；本次匿名请求 HTTPS 裸域未取得可用响应，不宣称跳转或业务可用。
- 官网首页静态 href/src 声明 `csr.infzm.com`、`images.infzm.com`、`passport.infzm.com`、`www.nfpeople.com`、`www.oeeee.com`、`www.southcn.com`、`at.alicdn.com`、`s96.cnzz.com`、`weibo.com`、`www.21jingji.com`、`beian.miit.gov.cn`。`infzm.com` 对照亦来自官网公开 href。只读取公开 HTML 和上述明确观测的状态，不执行脚本、不请求静态资源，不进入链接内的业务流程。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确主机 `www.infzm.com` 的全部路径随组，包括同主机新闻、客户端政策及可能存在的账号、订阅和付费内容路径，并非原生 App 专属。`infzm.com` 裸域为另域品牌入口，初始请求保持原策略；本次未成功取得裸域根页响应，不推断其跳转。另域登录、品牌、善择云平台、图片资源、其他媒体和社交入口保持独立匹配。`weibo.com` 仍走微博，`s96.cnzz.com` 仍走 Final。未登录、进入具体业务、订阅、下单、支付、下载或实测原生流量，不保证内容或服务可用。 同主机隐私入口随组；另域稿件传播统计政策与第三方说明链接保持独立匹配，不代表实测 SDK 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [南方周末隐私政策](https://www.infzm.com/help/privacy_policy.html)、[另域统计政策](https://static.nfzmy.com/zmy-data-collection/privacy-policy/sdklaw.html)。同主机 `/help/privacy_policy.html` 的实际链接包括 static.nfzmy.com 上的稿件传播统计政策及 open.weixin.qq.com、connect.qq.com、open.weibo.com、developer.umeng.com 上的说明。单独核对另域统计政策落地 HTTP 200，标题为《南方智媒云稿件传播数据统计隐私政策》。仅核对公开政策及链接，不据此认定运行时 SDK 请求。

新增排除对照（5 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`static.nfzmy.com`、`open.weixin.qq.com`、`connect.qq.com`、`open.weibo.com`、`developer.umeng.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`infzm.com`、`csr.infzm.com`、`images.infzm.com`、`passport.infzm.com`、`www.nfpeople.com`、`www.oeeee.com`、`www.southcn.com`、`at.alicdn.com`、`www.21jingji.com`、`beian.miit.gov.cn`。
- `MATCH → 🧭 Final`：`s96.cnzz.com`。
- `Weibo → 🟠 微博`：`weibo.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact public host `www.infzm.com` and all its paths are covered, including news, app policy and possible account, subscription and paid-content paths; it is not App-exclusive. The bare brand link `infzm.com` retains its route; no bare-root response was obtained and no redirect is assumed. Separate sign-in, branding, CSR platform, image, other media and social hosts keep their existing routes. `weibo.com` stays on Weibo and `s96.cnzz.com` stays on Final. No sign-in, business transactions, subscriptions, orders, payments, downloads or native App traffic were tested. The on-host privacy page matches this group. The separate publication-statistics policy and third-party notices retain their routes. Policy references alone do not demonstrate runtime SDK traffic. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
