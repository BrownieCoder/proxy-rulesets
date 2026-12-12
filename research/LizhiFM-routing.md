# 荔枝：公开入口分流依据

基线：`5e3a67b6bb6c3774b4ca15ab174f11c1b0a8f361`。新增 `DOMAIN,www.lizhi.fm` → `🎙️ 荔枝`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1093693053)：此条目为「荔枝-人人都是播客」；所列开发者网站是 `www.lizhi.fm`，隐私入口是另域 `short.lizhi.fm`，不是另一个「荔枝播客」App。
- [荔枝节目目录](https://www.lizhi.fm/song)：公开网页索引含荔枝节目目录，链接另域 `short.lizhi.fm` 封面、集团网站和招聘；未加载媒体或素材。本次直接匿名请求该目录和首页均返回 HTTP 403，无可读正文。
- [荔枝主播平台公开通知](https://nj.lizhi.fm/pub/notice?id=9&ntype=0)：同品牌的公开通知列出 `www.lizhi.fm` 为官网，页脚分开列荔枝与 `www.lzpipi.com` 上的荔枝播客。仅核对公开通知，不进入后台。
- [荔枝裸域](https://lizhi.fm/)：匿名请求返回 HTTP 301 到 `http://www.lizhi.fm/`。两段主机分别匹配；此处未用重定向来证明目标可以访问。

- [独立荔枝播客 App Store 条目](https://apps.apple.com/cn/app/id1536375624)的开发者隐私入口是 `m.lzpipi.com`，不同于本 App 的 `short.lizhi.fm` 以及另一个产品网站 `www.lzpipi.com`。

证据支持公开主机归属，不代表完整原生 App 流量。

## 作用与边界

仅官网主机全部路径随组，包括同主机的节目目录、主播页面和平台说明；裸域首次请求、另域图片或隐私政策、集团、招聘及另一个荔枝播客产品均不随组。匿名直连 `www` 首页与节目目录均返回 HTTP 403；网页索引可用于核对归属，不代表访问成功。未试听、登录、上传、下载或实测原生 App 流量。独立「荔枝播客」App 在商店所列的隐私主机 `m.lzpipi.com` 也保留原路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配：`ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏及既有 App 规则之后，SiriAI 和通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由官网引用）：`lizhi.fm`、`short.lizhi.fm`、`www.lizhiinc.com`、`lizhi2021.jobs.feishu.cn`、`nj.lizhi.fm`、`www.lzpipi.com`、`m.lizhifm.com`、`www.xiaoyuzhoufm.com`、`www.ximalaya.com`、`apps.apple.com`、`m.lzpipi.com`。另检查目标子域、相似标签及伪装后缀。

对照当前离线快照，`m.lzpipi.com`在新增规则前后均为 `ChinaMax → 🇨🇳 China-Global`。

## English scope

Only `www.lizhi.fm` and its paths are covered, including the on-host public programme and creator pages. The initial bare-domain request and separate asset, privacy, corporate, jobs and Lizhi Podcast product hosts retain their routes. Anonymous direct requests to the `www` homepage and programme directory returned HTTP 403; indexed pages were used for provenance. Playback, sign-in, uploads, downloads and native-app traffic were not tested.

The separate Lizhi Podcast app's store-listed privacy host `m.lzpipi.com` also retains its route.
