# 澎湃新闻：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.thepaper.cn` → `📰 澎湃新闻`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id878962716)：澎湃新闻。[官网](https://www.thepaper.cn/)静态 HTML 同时出现「澎湃新闻客户端」及相同的商店 ID；商店开发者隐私链接也使用该 www 主机。[商店政策入口](https://www.thepaper.cn/privacy_cy_policy.jsp) 匿名 GET 返回 HTTP 307 至同主机相对路径 `/privacy_cy_policy`，单独请求该路径返回 HTTP 302 至 www 根页；此链不作为政策正文。
- 2026-12-28 匿名 GET [澎湃新闻官网](https://www.thepaper.cn/) HTTP 200、无 Location，标题为「澎湃新闻-专注时政与思想-ThePaper.cn」。`https://thepaper.cn/` 返回 HTTP 301 至 `https://www.thepaper.cn/`，仅记录首跳。
- 官网首页静态 href/src 声明 `m.thepaper.cn`、`imgpai.thepaper.cn`、`apps.apple.com`、`o.alicdn.com`、`v.yunaq.com`、`www.sixthtone.com`、`www.pai-tech.net`、`www.ipshanghai.cn`、`www.douyin.com`、`weibo.com`、`beian.miit.gov.cn`。只读取公开 HTML 和上述明确观测的状态，不执行脚本、不请求静态资源，不进入链接内的业务流程。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确主机 `www.thepaper.cn` 的全部路径随组，包括同主机时政与思想栏目、客户端介绍及可能存在的互动、账户和订阅路径，并非原生 App 专属。裸域 `thepaper.cn` 首跳保持原策略，重定向至 www 后才进入本组。另域移动版、图片、应用商店、关联媒体、外部社交、备案及第三方资源入口保持独立匹配。`www.sixthtone.com`、`www.pai-tech.net` 保持 Final，`apps.apple.com` 保持 Apple，`www.douyin.com`、`weibo.com` 仍走抖音、微博。未登录、进入具体业务、订阅、下单、支付、下载或实测原生流量，不保证内容或服务可用。 同主机文章页随组，另域音视频、客户端与图片独立匹配；hm.baidu.com 仍由 Privacy 拒绝。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [澎湃新闻官网](https://www.thepaper.cn/)。官网内联数据的音频、高清视频、客户端链接和栏目图片分别声明 audios.thepaper.cn、cloudvideo.thepaper.cn、app.thepaper.cn、image.thepaper.cn；统计脚本 `hm.src` 指向 hm.baidu.com。未播放、访问下载入口或执行脚本。

新增排除对照（5 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`audios.thepaper.cn`、`cloudvideo.thepaper.cn`、`app.thepaper.cn`、`image.thepaper.cn`。
- `Privacy → REJECT`：`hm.baidu.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`thepaper.cn`、`m.thepaper.cn`、`imgpai.thepaper.cn`、`o.alicdn.com`、`v.yunaq.com`、`www.ipshanghai.cn`、`beian.miit.gov.cn`。
- `Apple → 🍎 Apple`：`apps.apple.com`。
- `MATCH → 🧭 Final`：`www.sixthtone.com`、`www.pai-tech.net`。
- `Douyin → 🎶 抖音`：`www.douyin.com`。
- `Weibo → 🟠 微博`：`weibo.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact public host `www.thepaper.cn` and all its paths are covered, including current affairs, commentary, client information and possible interactive, account and subscription pages; it is not App-exclusive. The bare host retains its route before redirecting to www. Separate mobile, image, App Store, related media, external social, registration and third-party resource hosts keep their existing routes. `www.sixthtone.com` and `www.pai-tech.net` remain Final, `apps.apple.com` stays on Apple, and `www.douyin.com` and `weibo.com` keep Douyin and Weibo respectively. No sign-in, business transactions, subscriptions, orders, payments, downloads or native App traffic were tested. On-host article pages are included; separate audio, video, client and image hosts retain their routes. Privacy still rejects hm.baidu.com. Only static declarations were checked, not playback, downloads or analytics execution. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
