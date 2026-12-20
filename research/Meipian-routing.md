# 美篇：公开入口分流依据

基线：`db02f624276f5935b5b629af8cb285eb1e58b7b2`。新增 `DOMAIN,www.meipian.cn` → `📝 美篇`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id987570993)：美篇，提供者为南京蓝鲸人网络科技有限公司；未列开发者网站，结构化隐私及产品说明的隐私、用户和会员协议均使用 `www.meipian.cn`。
- [美篇官网](https://www.meipian.cn/) 匿名 HTTP 200，标题明确美篇；裸域 `meipian.cn` 匿名 HTTP 301 至 www。公开首页导航声明 `www.jianpian.cn`、`www.meipian8.cn` 等别域链接和 `ss2.meipian.me` 素材；[关于页面](https://www.meipian.cn/about) 明确美篇 App 及产品沿革，并声明微博链接。
- [商店所列公开隐私协议](https://www.meipian.cn/29vb1v8v)：匿名 HTTP 200，明确关联美篇 App；同主机正文 HTML 静态声明 `ss-system-mpvolc.ivwen.com` 和 `player.youku.com` 等资源标签，未加载或执行。

- 官网静态 `mp-avatar` 组件资源声明包含 `ss-mpvolc.meipian.me`，未加载头像或访问用户主页。商店所列隐私协议公开正文另列 `www.umeng.com`、`www.csjplatform.com`、`yunxin.163.com`、`reg.163.com` 第三方官网或政策链接；只检查地址，不推断实际组件或 SDK 网络调用。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网精确主机全部路径随组，包括同主机公开作品、隐私、用户与会员协议以及可能存在的账号、编辑或分享入口。裸域初始请求保持原路由，跳转落地 www 后进入新组；另域电脑创作、素材（含头像静态声明）、媒体、微博及公开隐私协议中的第三方官网/政策链接保持原路由，`weibo.com` 仍走微博组，`www.csjplatform.com` 仍走 Final。未访问用户作品详情、登录、编辑、上传、发布、购买、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`www.jianpian.cn`、`ss2.meipian.me`、`www.meipian8.cn`、`weibo.com`、`ss-system-mpvolc.ivwen.com`、`player.youku.com`、`beian.miit.gov.cn`、`www.12377.cn`、`meipian.cn`、`ss-mpvolc.meipian.me`、`www.umeng.com`、`www.csjplatform.com`、`yunxin.163.com`、`reg.163.com`。`meipian.cn` 为实测裸域跳转首跳；其余为公开首页、关于或隐私页的静态链接/资源声明（包括头像和第三方网址），不推断实际 SDK 或业务请求。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.meipian.cn` and all its paths are covered, including on-host public posts, privacy, user and membership agreements and any account, editing or sharing paths. The bare host retains its route before redirecting to www. Separate desktop creation, assets (including the declared avatar host), media, Weibo and third-party website/policy hosts listed in the public privacy policy retain their routes; `weibo.com` remains Weibo and `www.csjplatform.com` remains Final. These are static references, not observed SDK calls. No user-post details, sign-in, editing, uploads, publishing, purchases, downloads or native traffic were tested.
