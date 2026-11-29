# 虎扑：公开入口分流依据

基线：`890048c57acf673839e8f20175f9cd9686a27569`。新增 `DOMAIN,www.hupu.com`，对应 `🏀 虎扑` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [虎扑官网](https://www.hupu.com/)：公开门户链接到移动站 `m.hupu.com`、下载介绍 `mobile.hupu.com` 和论坛 `bbs.hupu.com`，均为另域。
- [中国区 App Store](https://apps.apple.com/cn/app/id906632439)：确认虎扑客户端，开发者网站链接到 `mobile.hupu.com`，隐私政策链接到 `www.hupu.com`。
- [虎扑官方下载介绍](https://mobile.hupu.com/)：官方 App 介绍位于另域，并链接回官网；不纳入该下载主机，也未触发下载。 页脚也链接到独立的 CBA 子站 `cba.hupu.com`，与 NBA、足球子站一样保留原路由。

证据支持公开主机的服务归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机全部路径（含隐私政策）均随组。移动站、App 下载介绍、论坛、赛事子站和图片的其他主机不另纳入。未验证原生 App、登录、下载、论坛或播放链路。 规则按主机匹配，不按 URL 路径或进程匹配；若跳转到不同主机，按新主机独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项在安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`hupu.com`、`m.hupu.com`、`mobile.hupu.com`、`bbs.hupu.com`、`nba.hupu.com`、`soccer.hupu.com`、`cba.hupu.com`、`i11.hoopchina.com.cn`、`activity-static.hoopchina.com.cn`、`activity-static.hupu.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the Hupu web portal hostname `www.hupu.com` gets this DIRECT-first selector, including its privacy-policy path. Mobile, app-download, forum, sports, and asset hosts keep their existing routes. Native-app behavior and playback were not tested.

The separate CBA site `cba.hupu.com` retains its original route, like the NBA and football sites.
