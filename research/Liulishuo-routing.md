# 流利说·英语：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.liulishuo.com` → `🗣️ 流利说·英语`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id597364850)：流利说·英语。商店开发者网站为 `http://www.liulishuo.com`，本次 HTTP GET 301 到同主机 HTTPS，隐私链接另指 [商店政策入口](http://hybrid.liulishuo.com/lingome/shared_page.html)，匿名 GET 200，标题为英语流利说，未据此声称政策正文可读。[流利说官网](https://www.liulishuo.com/) 匿名 GET HTTP 200、无 Location，标题为英语流利说，HTML 明确列出流利说英语、懂你英语和雅思等产品。`https://liulishuo.com/` 同样 HTTP 200、无 Location，标题相同，本次未观测到服务端重定向。
- 首页 href 声明 `terms.liulishuo.com`、`weibo.com`、`www.12377.cn`、`www.shjbzx.cn`；静态资源标签声明 `cdn.llscdn.com`、`faas.llscdn.com`；HTML 另列 `xiezuo.liulishuo.com`。`hybrid.liulishuo.com` 为商店隐私链接，其脚本标签另列 `cc-b.llscdn.com`，`liulishuo.com` 为实测裸域。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`www.liulishuo.com` 全部路径随组，包含同主机多款语言产品、企业培训及可能存在的账号或学习入口，不专属于单款 App。裸域根页的 HTTP 首次响应未见服务端跳转，另域隐私、条款、写作、资源和外部网站分别匹配，`weibo.com` 仍走微博。未登录、录音、评测、上课、购买、下载或实测原生流量。 HTTP 200 且无 Location 仅说明没有服务端跳转。若 Android、iPhone 或 mobile 条件触发 `location.replace`，www 首请求进入流利说组，保留原路径和查询串的移动落地 m.liulishuo.com 及裸域仍走 ChinaMax。二维码另域独立匹配，www 声明的两项统计主机仍被 Privacy 拒绝。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [流利说 www 首页](https://www.liulishuo.com/)、[裸域首页](https://liulishuo.com/)。www 与裸域首页的首次 HTTP 响应均为 200、无 Location。两页内联代码若检测到 Android、iPhone 或 mobile 标识，会通过 `location.replace` 指向 m.liulishuo.com，并拼接原路径与查询串；仅检查代码，未执行跳转。裸域二维码静态声明另指 lls-payment.liulishuo.com、pt.liulishuo.com；www 页另列 www.google-analytics.com、static.hotjar.com 统计脚本。未扫码、支付或加载脚本。

新增排除对照（5 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`m.liulishuo.com`、`lls-payment.liulishuo.com`、`pt.liulishuo.com`。
- `Privacy → REJECT`：`www.google-analytics.com`、`static.hotjar.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`liulishuo.com`、`hybrid.liulishuo.com`、`cdn.llscdn.com`、`faas.llscdn.com`、`terms.liulishuo.com`、`xiezuo.liulishuo.com`、`www.12377.cn`、`www.shjbzx.cn`、`cc-b.llscdn.com`。
- `Weibo → 🟠 微博`：`weibo.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `www.liulishuo.com` match, including other language products, corporate learning and possible account or study pages. The initial bare-host HTTP response did not redirect. Separate privacy, terms, writing, resource and external hosts retain their routes, including Weibo for `weibo.com`. No sign-in, audio recording, assessments, classes, purchases, downloads or native traffic tested. HTTP 200 without Location describes the server response only. If the Android, iPhone or mobile branch runs, `location.replace` targets m.liulishuo.com with the original path and query. The www request matches Liulishuo; the mobile destination and bare host retain ChinaMax. QR destinations route separately and Privacy rejects both declared analytics hosts. No scripts, QR scans or payments were executed. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
