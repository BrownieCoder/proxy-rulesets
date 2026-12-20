# 美颜相机：公开入口分流依据

基线：`db02f624276f5935b5b629af8cb285eb1e58b7b2`。新增 `DOMAIN,www.meiyan.com` → `📷 美颜相机`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id592331499)：美颜相机主 App，开发者为 Meitu Technology Co., Ltd.；实际开发者网站使用 `meiyan.meipai.com`（同品牌公开页面），隐私及产品说明中的协议在 `pro.meitu.com`。不称商店直接列出目标 www 主机。
- [美图集团官网](https://www.meitu.com/zh)：匿名 HTTP 200，公开产品导航实际指向 [美颜相机官网](https://www.meiyan.com/)；后者匿名 HTTP 200、无主机跳转，标题明确 BeautyCam 美颜相机。
- 官网静态导航声明同主机美颜相机伴侣及 `xiuxiu.meitu.com`、`wink.meitu.com`、`kaipai.com`、`yunxiu.meitu.com`、`pc.meitu.com` 等相关产品的另域入口，未进入业务或加载素材。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网精确主机全部路径随组，包括同主机美颜相机伴侣及可能存在的拍摄、编辑、账号等入口。商店列出的另域开发者网站、隐私会员协议、美图集团及其他产品主机保持原路由；`xiuxiu.meitu.com` 仍走美图秀秀。未拍照、上传、编辑、登录、购买、下载或实测原生流量，不等同完整 App 覆盖。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`meiyan.meipai.com`、`pro.meitu.com`、`www.meitu.com`、`xiuxiu.meitu.com`、`wink.meitu.com`、`kaipai.com`、`yunxiu.meitu.com`、`pc.meitu.com`、`hr.meitu.com`。前两项来自商店，其他主机来自公开品牌页导航；仅确认声明，未访问相关业务。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.meiyan.com` and all its paths are covered, including the companion and any on-host camera, editing or account functionality. The separate store-listed developer and policy hosts, Meitu's corporate site and other product hosts retain their routes; `xiuxiu.meitu.com` remains MeituXiuXiu. No photography, uploads, editing, sign-in, purchases, downloads or native traffic were tested.
