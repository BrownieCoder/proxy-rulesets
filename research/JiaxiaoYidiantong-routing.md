# 驾校一点通：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.jxedt.com` → `🚘 驾校一点通`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id620262310)：驾校一点通。商店隐私链接为 [驾校一点通隐私入口](https://muses.jxedt.com/privacy/)，匿名 GET HTTP 200、无 Location，标题为驾校一点通，未据此断言可读完整政策。[官网首页](https://www.jxedt.com/) 匿名 GET HTTP 200、无 Location，公开标题与下载驾校一点通 APP 提示印证官网归属；`https://jxedt.com/` 首跳 HTTP 301 至 www。
- 首页 href/link 包含 `api.jxedt.com`、`jiaxiao.jxedt.com`、`jxt.jxedt.com`、`jxtweb.jxedt.com`、`m.jxedt.com`、`mnks.jxedt.com`、`user.jxedt.com`、`zgzks.jxedt.com`、`www.dongchedi.com`；静态资源标签还声明 `img.58cdn.com.cn`、`j1.58cdn.com.cn`、`j2.58cdn.com.cn`、`jxedt.oss-cn-beijing.aliyuncs.com`、`tracklog.58.com`。`jxedt.com` 为裸域首跳，`muses.jxedt.com` 来自商店隐私入口。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`www.jxedt.com` 全部路径随组，包括同主机驾考、驾校和产品介绍及可能存在的登录、考试、报名入口。裸域首跳不变，落地 www 后进入新组。另域移动站、隐私、驾校、用户、考试、共享 58 资源独立匹配，`tracklog.58.com` 仍由 Privacy 拒绝，`www.dongchedi.com` 保持懂车帝。未登录、答题、提交报名、支付、下载或实测原生流量。 官网同主机入口随组；社区配置域仍走 ChinaMax，hm.baidu.com 仍由 Privacy 拒绝。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [驾校一点通官网](https://www.jxedt.com/)。官网脚本的社区配置声明 kaoshiapi.jxedt.com，区别于既有 `api.jxedt.com`；`hm.src` 另列 hm.baidu.com。未运行脚本、调用社区接口或提交驾考资料。

新增排除对照（2 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`kaoshiapi.jxedt.com`。
- `Privacy → REJECT`：`hm.baidu.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`jxedt.com`、`muses.jxedt.com`、`api.jxedt.com`、`jiaxiao.jxedt.com`、`jxt.jxedt.com`、`jxtweb.jxedt.com`、`m.jxedt.com`、`mnks.jxedt.com`、`user.jxedt.com`、`zgzks.jxedt.com`、`img.58cdn.com.cn`、`j1.58cdn.com.cn`、`j2.58cdn.com.cn`、`jxedt.oss-cn-beijing.aliyuncs.com`。
- `Privacy → REJECT`：`tracklog.58.com`。
- `Dongchedi → 🚘 懂车帝`：`www.dongchedi.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `www.jxedt.com` are covered, including driving-school and exam information and possible sign-in, testing and enrollment pages. The bare host keeps its route before redirecting to www. Separate mobile, privacy, school, user, exam and shared 58 hosts retain their routes. Privacy still rejects `tracklog.58.com`; `www.dongchedi.com` stays on Dongchedi. No sign-in, test attempts, enrollment, payment, downloads or native traffic tested. On-host entries match this group. The separate community API declaration retains ChinaMax and Privacy still rejects hm.baidu.com. No scripts, community requests or learner submissions were made. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
