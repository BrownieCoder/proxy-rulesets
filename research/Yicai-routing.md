# 第一财经：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.yicai.com` → `📈 第一财经`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id375634597)：第一财经。开发者网站为 `http://www.yicai.com`，匿名 GET 返回 HTTP 301 至同主机 HTTPS；[商店移动端隐私政策](https://m.yicai.com/static/userlaw.html) 匿名 GET HTTP 200，标题为第一财经隐私政策，正文提及 App，静态链接含 `developer.umeng.com`、`www.zhihu.com`，不纳入 www 规则。
- 2026-12-28 匿名 GET [第一财经官网](https://www.yicai.com/) HTTP 200、无 Location，标题为「第一财经_专业创造价值」。`http://yicai.com/` 返回 HTTP 301 至 `https://www.yicai.com/`，仅记录首跳；HTTPS 裸域未取得可用响应，不外推其行为。
- 官网首页静态 href/src 声明 `m.yicai.com`、`imgcdn.yicai.com`、`liuyan.www.gov.cn`、`o.alicdn.com`、`www.googletagmanager.com`。`apps.apple.com` 是上文应用商店主机。只读取公开 HTML 和上述明确观测的状态，不执行脚本、不请求静态资源，不进入链接内的业务流程。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确主机 `www.yicai.com` 的全部路径随组，包括同主机新闻、直播介绍和可能存在的账户、订阅或付费内容入口，并非原生 App 专属。裸域 `yicai.com` 首跳保持原策略，重定向至 www 后才进入本组（仅确认 HTTP 裸域）。另域移动版及政策、素材、公共留言、标签与第三方政策/商店入口保持独立匹配。`www.googletagmanager.com` 仍由 Privacy 拒绝，`www.zhihu.com` 仍走知乎，`apps.apple.com` 仍走 Apple。未登录、进入具体业务、订阅、下单、支付、下载或实测原生流量，不保证内容或服务可用。 同主机直播或内容入口随组；另域音视频与智能体服务分别匹配。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [第一财经官网](https://www.yicai.com/)。官网预置数据中 `audioUrl` 指向 audiocdn.yicai.com，`VideoUrl` 声明 vms1.yicai.com、ycalvod.yicai.com，智能体栏目的 `externalLink` 另指 wenhai.yicai.com。仅核对公开字段，未加载音视频或进入智能体服务。

新增排除对照（4 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`audiocdn.yicai.com`、`vms1.yicai.com`、`ycalvod.yicai.com`、`wenhai.yicai.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`yicai.com`、`m.yicai.com`、`imgcdn.yicai.com`、`liuyan.www.gov.cn`、`o.alicdn.com`、`developer.umeng.com`。
- `Privacy → REJECT`：`www.googletagmanager.com`。
- `Zhihu → 💡 知乎`：`www.zhihu.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact public host `www.yicai.com` and all its paths are covered, including news, live-program information and possible account, subscription or paid-content pages; it is not App-exclusive. The bare host retains its route before redirecting to www (observed for HTTP bare only). Separate mobile and policy, asset, public-message, tag, external-policy and App Store hosts keep their existing routes. `www.googletagmanager.com` is still rejected by Privacy; `www.zhihu.com` and `apps.apple.com` stay on Zhihu and Apple respectively. No sign-in, business transactions, subscriptions, orders, payments, downloads or native App traffic were tested. Live and content entries on the exact website host are covered; separate audio, video and assistant-service hosts keep their policies. No playback or assistant session was tested. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
