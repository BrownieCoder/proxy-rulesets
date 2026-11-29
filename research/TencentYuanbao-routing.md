# 腾讯元宝：公开入口分流依据

基线：`890048c57acf673839e8f20175f9cd9686a27569`。新增 `DOMAIN,yuanbao.tencent.com`，对应 `🤖 腾讯元宝` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [腾讯元宝网页版](https://yuanbao.tencent.com/)：匿名打开可见元宝品牌和下载中心入口；未发送对话或测试下载。
- [腾讯元宝开放平台](https://open.yuanbao.tencent.com/)：开放平台是独立主机，不纳入网页版分流。 该页面还引用 `static.yuanbao.tencent.com` 的图片，素材主机也不随组。
- [中国区 App Store](https://apps.apple.com/cn/app/id6480446430)：确认腾讯科技（深圳）有限公司的元宝客户端；隐私政策位于 `privacy.qq.com`。
- [腾讯应用宝元宝条目](https://sj.qq.com/appdetail/com.tencent.hunyuan.app.chat)：在另域提供官方 Android 应用介绍，并引用 `pp.myapp.com` 素材；均不纳入。

证据支持公开主机的服务归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机全部路径均随组，包括网页版页面内向此主机发出的请求。独立开放平台、腾讯应用宝、隐私政策、素材、认证和后端的其他主机不另纳入。未登录、发消息、上传文件或触发下载；不保证原生 App 或跨服务功能完整。 规则按主机匹配，不按 URL 路径或进程匹配；若跳转到不同主机，按新主机独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项在安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`tencent.com`、`www.tencent.com`、`open.yuanbao.tencent.com`、`static.yuanbao.tencent.com`、`hunyuan.tencent.com`、`privacy.qq.com`、`sj.qq.com`、`pp.myapp.com`、`docs.qq.com`、`y.qq.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `yuanbao.tencent.com` gets a dedicated DIRECT-first selector. All paths on that hostname follow it; other hosts such as the open platform, privacy policy, and App Gallery are excluded. Native-app behavior, sign-in, messages, uploads, and downloads were not tested.

The Open Platform’s image host `static.yuanbao.tencent.com` also keeps its original route.
