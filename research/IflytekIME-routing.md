# 讯飞输入法：公开入口分流依据

基线：`27c9860b02f346f9e96323c42062275dbf085ae2`。新增 `DOMAIN,srf.xunfei.cn`，对应 `⌨️ 讯飞输入法` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1582446193)：开发者网站列为 `srf.xunfei.cn`，隐私链接起始也在同主机。
- [讯飞输入法官网](https://srf.xunfei.cn/)：匿名读取 HTTP 200，同主机[手机版介绍](https://srf.xunfei.cn/sj/)也返回 HTTP 200；只读取公开页面，未执行脚本或下载。
- [App Store 所列隐私入口](https://srf.xunfei.cn/help/private.html)：匿名观察该同主机入口返回 HTTP 301，指向另域 `s1.voicecloud.cn` 的政策正文；起始请求与跳转后请求分别匹配。
- [皮肤表情投稿说明](https://srf.xunfei.cn/inews/48/1029.html)的「录音转文字」导航指向另域 `www.iflyrec.com`。[内容开放平台入口](https://srf.xunfei.cn/open/)返回 HTTP 302，指向 `s1.voicecloud.cn`；未访问转录功能或提交内容。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机的全部路径随组，包括手机版介绍、App Store 所列隐私入口、皮肤表情投稿说明以及内容开放平台 `/open/` 的同主机起始请求；跳往 `s1.voicecloud.cn` 的后续请求、另域转录 `www.iflyrec.com`、统计、备案链接和其他科大讯飞服务均不随组。未下载安装、登录、输入、语音识别、云词库同步或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`xunfei.cn`、`www.xunfei.cn`、`x.xunfei.cn`、`www.iflytek.com`、`s1.voicecloud.cn`、`www.iflyrec.com`、`hm.baidu.com`、`beian.miit.gov.cn`、`www.beian.gov.cn`、`apps.apple.com`、`ime.sogou.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public website host `srf.xunfei.cn` is covered, including its mobile introduction, the initial App Store privacy request, skin submission instructions and the initial `/open/` request. The redirect destination `s1.voicecloud.cn`, the off-host transcription link `www.iflyrec.com`, off-host analytics and filing links, and other iFlytek sites keep their existing routes. Installation, sign-in, keyboard input, speech recognition, cloud dictionary sync and native-app traffic were not tested.
