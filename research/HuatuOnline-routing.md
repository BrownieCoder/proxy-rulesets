# 华图在线：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,v.huatu.com` → `📝 华图在线`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id940376535)：华图在线。商店开发者网站主机为 `v.huatu.com`，另域 [商店隐私政策](https://m.huatu.com/z/agree/htzxagree.html) 匿名 GET HTTP 200、标题为华图在线隐私权政策。[华图在线官网](https://v.huatu.com/) 匿名 GET HTTP 200、无 Location，标题为华图在线公职教育网络学习平台，含下载 APP 提示。`https://huatu.com/` 首跳 HTTP 302 至 `www.huatu.com`，并非该精确主机。
- 公开官网 href 列出 `www.huatu.com`、`m.huatu.com`、`m.v.huatu.com`、`cq.huatu.com`、`js.huatu.com`、`gd.huatu.com`、`ha.huatu.com`、`edu.163.com`、`edu.qq.com`、`learning.sohu.com`；静态标签声明 `u3.huatu.com`、`p.htwx.net`、`o.alicdn.com`；`huatu.com` 来自裸域首跳。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`v.huatu.com` 全部路径随组，包括同主机备考、听课软件介绍及可能存在的登录、选课入口。裸域及其 www 落地、另域移动版、隐私、地区站、外部教育站和共享资源分别匹配，未扩大至整个华图集团。未登录、报名、做题、上课、支付、下载或实测原生流量。 另域地区教育站仍走 ChinaMax；公开政策所列的运营商主机 wap.cmpassport.com 仍先被 Privacy 拒绝。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [华图在线官网](https://v.huatu.com/)、[公开隐私政策](https://m.huatu.com/z/agree/htzxagree.html)。官网导航另列六个地区站 he.huatu.com、sx.huatu.com、jl.huatu.com、nmg.huatu.com、fj.huatu.com、gs.huatu.com。商店所列的另域政策 HTML 另含运营商链接 wap.cmpassport.com。只核对页面声明，未打开地区业务或调用运营商认证。

新增排除对照（7 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`he.huatu.com`、`sx.huatu.com`、`jl.huatu.com`、`nmg.huatu.com`、`fj.huatu.com`、`gs.huatu.com`。
- `Privacy → REJECT`：`wap.cmpassport.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`huatu.com`、`www.huatu.com`、`m.huatu.com`、`m.v.huatu.com`、`cq.huatu.com`、`js.huatu.com`、`gd.huatu.com`、`ha.huatu.com`、`u3.huatu.com`、`p.htwx.net`、`o.alicdn.com`、`edu.163.com`、`edu.qq.com`、`learning.sohu.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only `v.huatu.com` is covered across all paths, including exam preparation, learning software information and possible account or course pages. The bare host and its www destination remain separate, as do mobile, privacy, regional, external education and shared asset hosts. No sign-in, enrollment, practice, lessons, payments, downloads or native traffic tested. The six regional sites retain ChinaMax; Privacy still rejects wap.cmpassport.com, listed separately in the linked policy. Neither regional services nor carrier authentication were accessed. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
