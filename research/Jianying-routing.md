# 剪映：公开入口分流依据

基线：`db02f624276f5935b5b629af8cb285eb1e58b7b2`。新增 `DOMAIN,www.capcut.cn` → `🎬 剪映`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1458072671)：剪映 iOS 主版，开发者为深圳市脸萌科技有限公司（非专业版 Mac）；未列开发者网站，隐私及正文协议使用 `lv.ulikecam.com`。
- [中国剪映官网](https://www.capcut.cn/)：匿名 HTTP 200，公开页面标题明确剪映，页脚静态链接与商店所列 [隐私入口](https://lv.ulikecam.com/clause/policy/pro) 一致；同主机 [移动端介绍](https://www.capcut.cn/mobile_portal) 匿名 HTTP 200 但静态内容有限，不称其直接指向商店。
- 根页面同时展示电脑端、AI、创作及插件等内容，声明 `jimeng.jianying.com`、`www.jianying.com` 等别域导航和 `vlabstatic.com`、字节素材子域的静态资源标签，未加载或执行。

- 官网所列 [隐私入口](https://lv.ulikecam.com/clause/policy/pro) 与 [用户协议](https://lv.ulikecam.com/clause/agreement/pro) 的匿名初始请求均 HTTP 301 至 `lf9-cdn-tos.draftstatic.com` 托管正文。隐私页声明 `lf26-cdn-tos.draftstatic.com` 关联政策链接，用户协议声明 `sf1-cdn-tos.douyinstatic.com` 素材许可链接；官网导航另指 `bytedance.larkoffice.com` 开放平台。仅核对公开跳转、静态链接，未进入后续业务。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅中国官网精确主机全部路径随组，包括同主机移动、桌面、创作、AI 与插件等入口及可能存在的账号或编辑服务。另域政策初始入口 `lv.ulikecam.com`、其 `lf9-cdn-tos.draftstatic.com` 落地正文及关联政策、许可链接均独立匹配；`sf1-cdn-tos.douyinstatic.com` 仍走抖音组。开放平台、素材、相关产品和海外 CapCut 保持原路由；`p16-seeyou-sg.ibyteimg.com` 与 `www.capcut.com` 仍走 TikTok 组。未登录、上传、编辑、生成、云同步、购买、下载或实测原生流量，不保证会员或地域功能可用。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`lv.ulikecam.com`、`lf3-lv-buz.vlabstatic.com`、`lf3-s.vlabstatic.com`、`ipolyfill-origin.bytedance.com`、`p11-seeyou-cn.byteimg.com`、`p16-seeyou-sg.ibyteimg.com`、`jimeng.jianying.com`、`www.jianying.com`、`www.capcut.com`、`lf9-cdn-tos.draftstatic.com`、`lf26-cdn-tos.draftstatic.com`、`sf1-cdn-tos.douyinstatic.com`、`bytedance.larkoffice.com`。`www.capcut.com` 为海外产品边界探针，不称中国官网引用；其余来自商店、官网静态声明、政策跳转及正文链接，不代表实际素材或业务请求。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.capcut.cn` and all its paths are covered, including mobile, desktop, creation, AI, plugin and any account or editing paths on that host. The off-host policy entry `lv.ulikecam.com`, its hosted text on `lf9-cdn-tos.draftstatic.com`, associated policy and license links retain their separate routes; `sf1-cdn-tos.douyinstatic.com` remains Douyin. The open-platform, asset, related-product and overseas CapCut hosts retain their routes: `p16-seeyou-sg.ibyteimg.com` and `www.capcut.com` remain on TikTok. No sign-in, uploads, editing, generation, cloud sync, purchases, downloads or native traffic were tested.
