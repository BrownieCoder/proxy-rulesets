# 百度文库：公开入口分流依据

基线：`e00803edeeedeeb4d72ebd503dfcb7c215ec0982`。新增 `DOMAIN,wenku.baidu.com`，对应 `📚 百度文库` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [百度文库官网](https://wenku.baidu.com/)：匿名访问同主机返回 HTTP 200，HTML 可见文库和相关栏目导航；实际引用 `wkstatic.bdimg.com`、`edu-wenku.bdimg.com` 及 `hm.baidu.com`，未加载别域资源。
- [中国区 App Store](https://apps.apple.com/cn/app/id426340811)：确认百度文库 App 及其网页、应用等入口说明；未列开发者网站，所列隐私政策使用别域 `tanbi.baidu.com`。
- [百度文库用户服务协议](https://edu-wenku.bdimg.com/v1/pc/protocols/pc-user-2025-1756439825082.html)：关联百度文库公开网页与客户端服务。该协议在另域，不随官网规则。

- 百度文库官网公开页面的工具配置将 PDF 转 Word 等入口指向 `converter.baidu.com`，将图片转文字、PDF 合并等入口指向 `box.baidu.com`；只读取公开页面，未访问工具入口或上传文件。

官方资料与匿名观察支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅文库官网主机的全部路径随组，不能按路径区分同主机的文档、AI 或其他请求。另域工具、登录、隐私、素材、地图、网盘及其他百度服务不随组。未实测登录、文档读取或下载、AI 生成、会员付款或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`wkstatic.bdimg.com`、`edu-wenku.bdimg.com`、`hm.baidu.com`、`tanbi.baidu.com`、`wk.baidu.com`、`passport.baidu.com`、`wappass.baidu.com`、`www.baidu.com`、`map.baidu.com`、`pan.baidu.com`、`converter.baidu.com`、`box.baidu.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `wenku.baidu.com` gets a DIRECT-first selector. All paths on that host follow it, including document or AI paths on this host. Separate document tools on `converter.baidu.com` and `box.baidu.com`, as well as separate account, privacy, asset, Maps and Drive hosts, retain their existing routes. Sign-in, document access and downloads, AI generation, subscriptions and native-app traffic were not tested.
