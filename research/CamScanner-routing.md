# 扫描全能王：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,www.camscanner.com` → `📄 扫描全能王`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id388627783)：扫描全能王免费主 App 条目（不混同付费版及 HD 版）。所列开发者网站为 `www.camscanner.com`，隐私入口是 `v3.camscanner.com`。
- [CamScanner 官网](https://www.camscanner.com/)：匿名 HTTP 200 的全球英文产品页；HTML 声明 `static-cdn.camscanner.com` 素材、`blog.camscanner.com` 博客和 `open.camscanner.com` 网页政策等另域引用，均未请求。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

此规则覆盖全球官网主机全部语言和工具路径，不限中国区。博客、素材、另域隐私与开放站点保持原路由；未打开文件、运行 OCR/PDF 工具、上传、登录、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`camscanner.com`、`static-cdn.camscanner.com`、`blog.camscanner.com`、`open.camscanner.com`、`v3.camscanner.com`、`apps.apple.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.camscanner.com` is covered, including all its language and tool paths. This is a global website, not a China-only endpoint. Separate blog, asset, privacy and open-site hosts retain their routes. No documents, OCR/PDF tools, uploads, sign-in, downloads or native traffic were tested.
