# 咪咕视频：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,www.miguvideo.com` → `📺 咪咕视频`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id787130974)：此条目为咪咕视频，不是 HD 版；所列隐私入口使用 `passport.migu.cn`。
- [咪咕视频官网](https://www.miguvideo.com/)：匿名响应 HTTP 200。公开 HTML 的序列化页面数据声明同主机内容和另域 `passport.migu.cn`、`kf.migu.cn`、`img.cmvideo.cn` 等引用；不代表这些链接已发出请求。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网的全部路径随组，另域政策、客服、素材、移动站及咪咕音乐不会随组。仅检查匿名静态页面及其公开链接声明，未加载媒体、播放、登录、开通会员、下载或测量原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`miguvideo.com`、`m.miguvideo.com`、`pcdown.miguvideo.com`、`passport.migu.cn`、`kf.migu.cn`、`img.cmvideo.cn`、`www.migu.cn`、`music.migu.cn`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.miguvideo.com` and its on-host paths are covered. Separate policy, support, assets and mobile sites, as well as Migu Music, keep their routes. Only public HTML and link declarations were inspected, not streaming, sign-in, membership, downloads or native traffic.
