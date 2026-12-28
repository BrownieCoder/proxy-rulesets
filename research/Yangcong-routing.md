# 洋葱学园：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,yangcongxueyuan.com` → `🧅 洋葱学园`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id990959871)：洋葱学园。商店开发者网站指向 [洋葱旧域](https://yangcong345.com/)，其根页匿名 GET HTTP 301 至 [洋葱学园官网](https://yangcongxueyuan.com/)，落地 HTTP 200、无 Location，标题为洋葱学园智能学习科创企业，正文含扫码下载洋葱学园 App。`https://www.yangcong345.com/` 与 `https://www.yangcongxueyuan.com/` 亦分别返回 HTTP 302 至这一裸域。[商店隐私入口](https://yangcong345.com/mobile_user_agreement_4.0.html) 匿名 GET HTTP 200、无 Location，标题仍为洋葱数学，不据旧品牌页推断当前政策文本。
- 官网静态导航与资源标签列 `school.yangcongxueyuan.com`、`fp.yangcong345.com`；旧域政策入口另声明 `o67yc4vxc.qnssl.com`，未加载资源。`www.yangcongxueyuan.com`、`www.yangcong345.com`、`yangcong345.com` 来自首跳观测。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确裸域 `yangcongxueyuan.com` 的全部路径随组，包括同主机集团介绍、家长或其他产品页面及可能存在的账号入口；不是通配规则。旧域与 www 首跳仍独立匹配，跳转至本裸域后才入组；另域学校站、隐私链接和资源保留原路由。未登录、访问课程、报名、付款、下载或实测原生流量。 旧域 `yangcong345.com/mobile_user_agreement_4.0.html` 仍按原主机匹配。HTTP 分支 sdk.zhugeio.com 保持 Final，HTTPS 分支 zgsdk.zhugeio.com 仍被 Privacy 拒绝，不能据此认定原生 App 实际加载它们。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [商店所列政策入口](https://yangcong345.com/mobile_user_agreement_4.0.html)。商店所列旧域 `/mobile_user_agreement_4.0.html` 的内联统计配置按协议声明 HTTP 的 sdk.zhugeio.com 和 HTTPS 的 zgsdk.zhugeio.com。只核对声明，不加载资源、不执行脚本，不推断当前原生 App 的调用。

新增排除对照（2 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `MATCH → 🧭 Final`：`sdk.zhugeio.com`。
- `Privacy → REJECT`：`zgsdk.zhugeio.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`www.yangcongxueyuan.com`、`www.yangcong345.com`、`yangcong345.com`、`fp.yangcong345.com`、`school.yangcongxueyuan.com`、`o67yc4vxc.qnssl.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact bare host `yangcongxueyuan.com` matches across all paths, including company, parent-facing, other product and possible account pages. The former host and www entries retain their routes until redirection reaches this bare host. Separate school, privacy and asset hosts are excluded. No sign-in, course access, enrollment, payments, downloads or native traffic tested. The legacy `yangcong345.com/mobile_user_agreement_4.0.html` entry stays on its original host. The declared HTTP host sdk.zhugeio.com retains Final; Privacy rejects the HTTPS host zgsdk.zhugeio.com. No scripts or analytics were loaded; this is not native traffic evidence. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
