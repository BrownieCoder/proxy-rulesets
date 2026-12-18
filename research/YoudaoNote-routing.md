# 有道云笔记：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,note.youdao.com` → `📝 有道云笔记`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id450748070)：有道云笔记 iOS 版条目，所列隐私入口是同 `note.youdao.com`，不称商店列出了开发者网站。
- [有道云笔记官网](https://note.youdao.com/)：匿名响应 HTTP 200，公开 HTML 声明 `co.youdao.com`、`artifact.lx.netease.com`、`youdaonote.qiyukf.com` 与网易其他产品链接；未进入功能或安装包。

- 官网公开 HTML 另声明 `itunes.apple.com` 的 App Store 条目（id 450748070）与 `weibo.com` 链接，只检查静态声明，未进入商店或微博。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

同主机全部路径随组，包括可能存在的账号、笔记或分享服务。另域安装包、客服和网易其他产品保持原路由；`itunes.apple.com` 仍走 Apple 组，`weibo.com` 仍走微博组。未打开用户笔记、登录、同步、OCR、上传、下载或测量原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`www.youdao.com`、`co.youdao.com`、`artifact.lx.netease.com`、`youdaonote.qiyukf.com`、`mail.163.com`、`qiye.163.com`、`waimao.163.com`、`dict.youdao.com`、`itunes.apple.com`、`weibo.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `note.youdao.com` and all its paths are covered, including any same-host account, note or sharing paths. Off-host installers, support and other NetEase products retain their routes. `itunes.apple.com` still uses Apple and `weibo.com` still uses Weibo. No private notes, sign-in, sync, OCR, uploads, downloads or native traffic were tested.
