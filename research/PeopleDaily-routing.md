# 人民日报：公开入口分流依据

基线：`82a5a91cde6455cfe6a5e975acb96931016d091a`。新增 `DOMAIN,www.peopleapp.com` → `📰 人民日报`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id625077646)：人民日报手机 App，开发者为人民日报社（非人民日报 HD）；商店开发者网站与隐私链接均使用 `app.peopleapp.com`，不称其直接列出目标 www 主机。
- [人民日报公开门户](https://www.peopleapp.com/)：匿名根请求 302 至同主机 `/home`，单独读取落地页 HTTP 200；页面的 App Store 导航实际指向同一条目，Android 导航指向 `sj.qq.com`。
- [落地页](https://www.peopleapp.com/home) 静态 HTML 声明 `cdnpeoplefront.aikan.pdnews.cn`、`cdnjdphoto.aikan.pdnews.cn` 资源及人民网、新华网、央视网友情链接，未加载素材或访问内容功能。

- 官网 `/home` 的静态 `link`/`script` 标签引用共享播放器资源 `g.alicdn.com` 与监测脚本 `wkbrs1.tingyun.com`，内联代码声明 `hm.baidu.com/hm.js`；仅检查 HTML，不加载或执行。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括同主机新闻、报刊、直播及可能存在的账号和问政入口。另域政策、图片、共享播放器、监测脚本、下载与其他媒体入口保持原路由；`g.alicdn.com` 仍走 ChinaMax，`wkbrs1.tingyun.com` 仍走 Final，`hm.baidu.com` 仍由 Privacy 拒绝；`apps.apple.com` 仍走 Apple 组。未登录、播放、提交问政、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`app.peopleapp.com`、`cdnpeoplefront.aikan.pdnews.cn`、`cdnjdphoto.aikan.pdnews.cn`、`sj.qq.com`、`apps.apple.com`、`www.people.com.cn`、`www.news.cn`、`www.cctv.com`、`peopleapp.com`、`g.alicdn.com`、`wkbrs1.tingyun.com`、`hm.baidu.com`。其中 `peopleapp.com` 为额外裸域边界探针，不是观察到的页面引用。其余对照来自商店及公开门户声明。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.peopleapp.com` and all its paths are covered, including on-host news, newspaper, live and any account or public-service paths. Separate policy, asset, download, shared player and monitoring-script hosts retain their routes: `g.alicdn.com` remains ChinaMax, `wkbrs1.tingyun.com` remains Final and `hm.baidu.com` remains Privacy/REJECT; `apps.apple.com` remains Apple. No sign-in, playback, public-service submissions, downloads or native-app traffic were tested.
