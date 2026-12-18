# 石墨文档：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,shimo.im` → `📄 石墨文档`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1013727678)：石墨文档国区条目开发者网站在 `shimo.im`，所列隐私链接为同主机 `/agreement`。
- [石墨文档官网](https://shimo.im/)：匿名 HTTP 200 的公开官网；HTML 声明 `as.smgv.cn` 资源、`open.shimo.im` 开放入口、`shimo.net` 等另域链接。未打开任何文档或加载素材。
- [商店所列协议入口](https://shimo.im/agreement)：公开页面同列服务条款与隐私说明；官网页脚另有同主机 `/agreements/privacy`，不把前者称作最新政策版本。

- 官网公开 HTML 静态配置声明上传主机 `uploader.shimo.im` 与 WebSocket 主机 `ws.shimo.im`，未调用。 [官方帮助文档](https://shimo.im/help/articles/AVKGPCEIABOGS.html)说明新版文档使用 `shimo.im/docs/`、旧版使用 `shimo.im/doc/`，未打开用户文档。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

此规则按 `shimo.im` 匹配全部路径，不能把公开营销、协议与同主机账号、文档（`/docs/` 和旧 `/doc/`）或协作路径拆开。另域上传、WebSocket、开放平台、素材、招聘及其他服务保持原路由。未打开用户文档、登录、上传、协作、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`www.shimo.im`、`shimo.net`、`open.shimo.im`、`as.smgv.cn`、`h5.dingtalk.com`、`app.mokahr.com`、`weibo.com`、`uploader.shimo.im`、`ws.shimo.im`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `shimo.im` and all its paths are covered; public marketing and agreement paths cannot be isolated from same-host account, document (`/docs/` and legacy `/doc/`) or collaboration paths. Separate uploader, WebSocket, open-platform, asset, recruitment and other service hosts retain their routes. No users’ documents, sign-in, uploads, collaboration, downloads or native traffic were tested.
