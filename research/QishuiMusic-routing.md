# 汽水音乐：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,qishui.douyin.com` → `🎵 汽水音乐`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1605585211)：汽水音乐国区条目，所列隐私入口及产品说明中的会员协议使用 `luna-web.douyin.com`；不称商店直接链接官网。
- [汽水音乐官网](https://qishui.douyin.com/)：匿名响应 HTTP 200，静态页面声明 `luna-web.douyin.com`、`www.qishui.com`、`music.douyin.com`、`creator.douyin.com` 等别域导航及下载或素材引用，未打开目的地。

- 官网公开 HTML 的 `script` 和 `link` 标签另声明共享脚本主机 `ipolyfill.edge-byted.com`；仅检查静态声明，未加载或执行脚本。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组；另域隐私、会员、下载站、创作与共享素材（含 `ipolyfill.edge-byted.com`）独立匹配，不扩大到整个抖音体系。未加载素材、播放、登录、发布、付费、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`luna-web.douyin.com`、`www.qishui.com`、`music.douyin.com`、`creator.douyin.com`、`lf-luna-release.qishui.com`、`lf-luna.qishui.com`、`lf3-cdn-tos.bytescm.com`、`p26-luna.douyinpic.com`、`ipolyfill.edge-byted.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `qishui.douyin.com` and its paths are covered. Separate privacy, membership, download, creator and shared asset hosts (including `ipolyfill.edge-byted.com`) retain their routes; this is not a Douyin-wide rule. Assets, playback, sign-in, publishing, payments, downloads and native traffic were not tested.
