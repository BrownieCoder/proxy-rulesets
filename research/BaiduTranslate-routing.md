# 百度翻译：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,fanyi.baidu.com` → `🌐 百度翻译`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id605670941)：百度翻译国区条目所列隐私入口位于 `fanyi-app.baidu.com`，不称商店直接链接官网。
- [百度翻译官网](https://fanyi.baidu.com/)：匿名根请求 302 到同主机 `/mtpe-individual/multimodal`，落地 200 的静态壳；HTML 声明 `fanyi-cdn.cdn.bcebos.com` 素材和 `passport.baidu.com` 等引用，未进入功能。
- [百度翻译 App 公开介绍](https://fanyi.baidu.com/appdownload/download.html)：同主机公开介绍匿名 HTTP 200，有百度翻译 App 介绍；未扫码、下载或调用翻译服务。

- [百度翻译开放平台](https://fanyi-api.baidu.com/product/153)为独立公开介绍入口；同主机 App 介绍页静态 HTML 另声明 `appgallery.huawei.com` 应用市场链接。未调用 API、下载或打开市场。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

同主机全部路径随组，包括可能存在的 AI、文档、同传或会员功能；另域隐私、素材、认证与账号、翻译开放平台和华为应用市场保持原路由。只核对公开网页入口，未提交文本、上传文件、调用翻译服务、登录、购买、下载或测量原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`fanyi-app.baidu.com`、`fanyi-cdn.cdn.bcebos.com`、`passport.baidu.com`、`wefan.baidu.com`、`weibo.com`、`www.baidu.com`、`apps.apple.com`、`fanyi-api.baidu.com`、`appgallery.huawei.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `fanyi.baidu.com` and all its paths are covered, including any on-host AI, document, interpretation or membership functionality. Off-host policy, asset and account hosts, the translation developer platform (`fanyi-api.baidu.com`) and Huawei AppGallery (`appgallery.huawei.com`) retain their routes. No text submission, uploads, translation requests, sign-in, purchases, downloads or native traffic were tested.
