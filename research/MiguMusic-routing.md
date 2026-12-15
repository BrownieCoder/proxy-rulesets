# 咪咕音乐：公开入口分流依据

基线：`d6a7775190a259a13ec2ed7496cda24b92c6d052`。新增 `DOMAIN,music.migu.cn` → `🎧 咪咕音乐`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id725215315)：本条目为咪咕音乐；开发者网站在 `music.migu.cn`，隐私入口在 `passport.migu.cn`。
- [咪咕音乐官网](https://music.migu.cn/)：匿名根请求 301 至同主机 `/v5/`，静态落地壳返回 200，未执行 JS 或加载其他资源。

- [咪咕音乐彩铃版介绍](https://y.migu.cn/app/beta.html?channel=014025B)由独立的 `y.migu.cn` 提供，只核对公开介绍、不触发下载或彩铃操作。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

音乐官网全部路径随组，另域隐私、咪咕视频与其他集团站点不随组。仅核对同主机跳转和静态网页壳，未渲染脚本、播放、使用彩铃、登录、付费、下载或测量原生流量。彩铃版产品介绍 `y.migu.cn` 保留原路由，不随音乐官网组。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`migu.cn`、`www.migu.cn`、`passport.migu.cn`、`www.miguvideo.com`、`y.qq.com`、`www.kugou.com`、`y.migu.cn`。另外检查目标的子域、相似标签和伪装后缀。

以固定离线快照比较新增规则前后：`y.migu.cn` 为 `ChinaMax → 🇨🇳 China-Global`，路由均不变。

## English scope

Only `music.migu.cn` and its paths are covered. The separate privacy and group sites, including Migu Video, retain their routes. Only the same-host redirect and static HTML shell were inspected; rendering, playback, ringback tones, sign-in, purchases, downloads and native traffic were not tested.

The ringback-tone edition’s product page on `y.migu.cn` retains its route outside the music website selector.
