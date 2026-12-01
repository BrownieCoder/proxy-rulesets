# 腾讯新闻：公开入口分流依据

基线：`85899a4adcf21d02f289a00bd40f033c691cdd4d`。新增 `DOMAIN,news.qq.com`，对应 `📰 腾讯新闻` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [腾讯新闻门户](https://news.qq.com/)：公开页展示腾讯网新闻入口的标题，并引用 `i.news.qq.com`、`video.qq.com` 的 iframe，均在另域。
- [腾讯新闻客户端下载入口](https://news.qq.com/mobile/)：本轮匿名访问跳转至同主机 `/download`，公开页面引用 `i.news.qq.com` 的 iframe 和共享素材 `mat1.gtimg.com`；未验证嵌入页面或安装包。
- [中国区 App Store](https://apps.apple.com/cn/app/id399363156)：确认腾讯新闻客户端与开发者，网站栏目指向 `news.qq.com`，开发者隐私链接使用别域 `r.inews.qq.com`。

证据支持公开主机的归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机所有路径均随组，包括门户与下载介绍页的请求。新闻或视频 iframe、隐私政策、素材、账号和其他业务主机不另纳入。未验证 iframe 渲染、安装、登录、订阅或播放链路，不代表完整原生 App。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机跳转独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`qq.com`、`i.news.qq.com`、`mat1.gtimg.com`、`r.inews.qq.com`、`new.qq.com`、`privacy.qq.com`、`film.qq.com`、`video.qq.com`、`v.qq.com`、`yuanbao.tencent.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `news.qq.com` gets a dedicated DIRECT-first selector, including requests to the portal and download-introduction pages on that hostname. Embedded news or video, privacy and other hosts are excluded. The native app, iframe content, installation, sign-in and playback were not tested.
