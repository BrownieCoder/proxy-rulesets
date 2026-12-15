# 知识星球：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.zsxq.com` → `🌟 知识星球`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1039749242)：知识星球国区条目的隐私入口指向另域 `support.zsxq.com`，不称有开发者官网字段。
- [知识星球官网](https://www.zsxq.com/)：匿名 HTTP 200，公开介绍的 App Store 链接对应同一条目；页面声明 `wx.zsxq.com`、`garden.zsxq.com`、`doc.zsxq.com` 等另域链接，未进入相应功能。
- [知识星球隐私政策](https://support.zsxq.com/privacy.html)：公开政策将 `www.zsxq.com` 与知识星球 App 同列；政策主机本身不在规则中。

- [知识星球官网](https://www.zsxq.com/)的下载区与常见问题列出 `apps.apple.com` 和 `appgallery.huawei.com`；仅核对公开链接，未验证上架状态、下载或安装。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机的全部路径随组；另域网页版社群、账号、文件、客服和政策不随组。仅核对公开介绍和链接，未登录、加入社群、访问付费内容、上传文件、下载或实测原生 App 流量。官网列出的 `apps.apple.com` 仍走 Apple 策略；`appgallery.huawei.com` 保留原 ChinaMax 路由。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`zsxq.com`、`wx.zsxq.com`、`garden.zsxq.com`、`doc.zsxq.com`、`cs.zsxq.com`、`security.zsxq.com`、`support.zsxq.com`、`wj.qq.com`、`a.app.qq.com`、`apps.apple.com`、`appgallery.huawei.com`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`apps.apple.com` 为 `Apple → 🍎 Apple`；`appgallery.huawei.com` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `www.zsxq.com` and its paths are covered. Separate community, account, file, support and policy hosts keep their routes. Sign-in, joining groups, paid content, uploads, downloads and native traffic were not tested.

The linked `apps.apple.com` still matches the Apple policy; `appgallery.huawei.com` retains its ChinaMax route.
