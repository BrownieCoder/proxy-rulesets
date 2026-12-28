# 豆果美食：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.douguo.com` → `🥗 豆果美食`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：豆果美食](https://apps.apple.com/cn/app/id434212566) 的应用介绍列明官网 `www.douguo.com`，开发者网站及隐私政策链接同主机，介绍另列 `m.douguo.com` 的移动政策入口；`apps.apple.com` 是商店主机。
- [豆果美食首页](https://www.douguo.com/) 匿名 HTTPS GET 返回 HTTP 200、无 Location，标题为菜谱与美食社区。HTTPS 裸域 `douguo.com` 首跳 301 至 www。首页静态导航声明 `m.douguo.com`、`passport.douguo.com`、`web198.daix.cn`、`www.360kuai.com`、`credit.szfw.org`、`beian.miit.gov.cn`、`www.beian.gov.cn`；静态资源标签声明 `cp1.douguo.com`、`i1.douguo.com`、`tx1.douguo.com`。仅核对 HTML 与跳转首跳，未进入菜谱详情、账号或业务链接。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网同主机全部路径随组，包括菜谱、社区以及可能存在的用户、会员和订单路径。裸域 `douguo.com` 首跳沿用原策略，落地 www 后才进入新组；移动站、另域账号入口、静态资源和第三方链接各自选路。未登录、投稿、购买、下载或实测原生 App。 统计域 hm.baidu.com 和 HTTPS 推送域 zz.bdstatic.com 保持 Privacy 拒绝，HTTP 推送域 push.zhanzhang.baidu.com 保留 ChinaMax。协议影响脚本选择的主机，不是本规则的匹配条件。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [豆果美食官网](https://www.douguo.com/)。首页 `hm.src` 声明 hm.baidu.com，`bp.src` 依照页面协议选择 HTTPS 分支 zz.bdstatic.com 或 HTTP 分支 push.zhanzhang.baidu.com。只读取内联代码，不执行统计或触发链接推送。

新增排除对照（3 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `Privacy → REJECT`：`hm.baidu.com`、`zz.bdstatic.com`。
- `ChinaMax → 🇨🇳 China-Global`：`push.zhanzhang.baidu.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`douguo.com`、`m.douguo.com`、`passport.douguo.com`、`cp1.douguo.com`、`i1.douguo.com`、`tx1.douguo.com`、`web198.daix.cn`、`www.360kuai.com`、`credit.szfw.org`、`beian.miit.gov.cn`、`www.beian.gov.cn`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `www.douguo.com` share this policy, including recipe, community and possible account, membership or order paths. The bare domain keeps its original route before redirecting to www. Separate mobile, account, asset and third-party hosts retain their routes. No sign-in, publishing, purchases, downloads or native traffic were tested. Privacy rejects the analytics host hm.baidu.com and HTTPS push host zz.bdstatic.com; the HTTP alternative push.zhanzhang.baidu.com retains ChinaMax. The static script selects a host by protocol, but this rule matches hosts, not protocols. No script was executed. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
