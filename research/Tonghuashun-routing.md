# 同花顺：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,m.10jqka.com.cn` → `📈 同花顺`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id303191318)：同花顺。商店的开发者网站为 `http://m.10jqka.com.cn/`，独立匿名 HTTP GET 200、无 Location；商店另列[独立隐私入口](https://ozone.10jqka.com.cn/tg_templates/doubleone/2018/privacyPolicy/index.html)，仅核对地址。移动根页实际静态 href 将 `www.10jqka.com.cn` 标为电脑版；[桌面官网](https://www.10jqka.com.cn/) 匿名 GET HTTP 200，另行声明 `stock.10jqka.com.cn`、`fund.10jqka.com.cn`、`goodsfu.10jqka.com.cn`、`news.10jqka.com.cn`、`download.10jqka.com.cn`、`job.10jqka.com.cn` 及 `u.thsi.cn`。
- 2026-12-28 匿名 GET [同花顺移动官网](https://m.10jqka.com.cn/) HTTP 200、无 Location，标题为「手机同花顺财经__让投资变得更简单」。`https://10jqka.com.cn/` 返回 HTTP 301 至 `https://www.10jqka.com.cn/`，仅记录首跳，不能推断向移动站跳转。
- 移动版首页静态 href/src 声明 `www.10jqka.com.cn`、`upass.10jqka.com.cn`、`vote.10jqka.com.cn`、`t.10jqka.com.cn`、`data.hexin.cn`、`i.thsi.cn`、`s.thsi.cn`、`thsf2e-etf-fund-catch.ai.yingfund.com`。只读取公开 HTML 和上述明确观测的状态，不执行脚本、不请求静态资源，不进入链接内的业务流程。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确主机 `m.10jqka.com.cn` 的全部路径随组，包括同主机行情与财经资讯及可能存在的登录、交易或产品路径，非交易接口专属主机，并非原生 App 专属。裸域 `10jqka.com.cn` 本次 HTTPS 301 落地电脑版 www，首跳与落地均不进入移动组。另域桌面站、登录、反馈、政策、证券、基金、期货、资讯、下载、招聘及静态资源入口保持独立匹配。`thsf2e-etf-fund-catch.ai.yingfund.com` 仍走 Final，不推断该声明主机用途。未登录、进入具体业务、订阅、下单、支付、下载或实测原生流量，不保证内容或服务可用。 移动官网随组；另域商店、评论及统计声明分别选路。itunes.apple.com 保持 Apple，hm.baidu.com 保持 Privacy 拒绝，静态声明不等于实际下载。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [同花顺移动官网](https://m.10jqka.com.cn/)。移动官网静态 HTML 在注释中的商店链接列出 itunes.apple.com，`data-href` 列出 a.myapp.com，配置及注释另列 a.app.qq.com。评论与统计主机 comment.10jqka.com.cn、hm.baidu.com 出现在脚本文本。未将注释当作已启用链接，未执行脚本、下载、评论或交易。

新增排除对照（5 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `Apple → 🍎 Apple`：`itunes.apple.com`。
- `ChinaMax → 🇨🇳 China-Global`：`a.myapp.com`、`a.app.qq.com`、`comment.10jqka.com.cn`。
- `Privacy → REJECT`：`hm.baidu.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`10jqka.com.cn`、`www.10jqka.com.cn`、`upass.10jqka.com.cn`、`vote.10jqka.com.cn`、`t.10jqka.com.cn`、`data.hexin.cn`、`i.thsi.cn`、`s.thsi.cn`、`ozone.10jqka.com.cn`、`stock.10jqka.com.cn`、`fund.10jqka.com.cn`、`goodsfu.10jqka.com.cn`、`news.10jqka.com.cn`、`download.10jqka.com.cn`、`job.10jqka.com.cn`、`u.thsi.cn`。
- `MATCH → 🧭 Final`：`thsf2e-etf-fund-catch.ai.yingfund.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact public host `m.10jqka.com.cn` and all its paths are covered, including quotes, financial news and possible sign-in, trading or product pages; this is not a dedicated trading interface; it is not App-exclusive. The observed HTTPS bare-host 301 redirect leads to desktop www; neither hop is in the mobile group. Separate desktop, sign-in, feedback, policy, securities, fund, futures, news, download, recruitment and asset hosts keep their existing routes. `thsf2e-etf-fund-catch.ai.yingfund.com` remains Final; the host declaration alone does not establish its function. No sign-in, business transactions, subscriptions, orders, payments, downloads or native App traffic were tested. The mobile website matches this group. Separate store, comment and analytics hosts retain their routes. itunes.apple.com remains Apple and Privacy rejects hm.baidu.com. A commented-out link is not evidence of an active download. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
