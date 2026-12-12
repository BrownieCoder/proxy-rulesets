# 七猫免费小说：公开入口分流依据

基线：`890048c57acf673839e8f20175f9cd9686a27569`。新增 `DOMAIN,xiaoshuo.wtzw.com`，对应 `🐱 七猫免费小说` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [七猫免费小说官方 App 介绍](https://xiaoshuo.wtzw.com/)：公开介绍注明七猫免费小说，iPhone 入口链接中国区 App Store，Android 入口引用另域 `download.wtzw.com`；未触发下载。
- [中国区 App Store](https://apps.apple.com/cn/app/id1387717110)：确认七猫免费小说及发行方，开发者网站和 App 隐私政策链接均指向 `xiaoshuo.wtzw.com`。
- [七猫中文网](https://www.qimao.com/)：独立的文学网站公开主页链接到七猫免费小说 App 介绍；前者及 `zuozhe.qimao.com` 作者站不纳入此次分流。

证据支持公开主机的服务归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机全部路径（含 App 介绍和 App Store 所列隐私政策链接）均随组。七猫中文网、独立作者站、实际 Android 安装文件主机和其他素材主机不另纳入。未验证安装、登录、原生阅读或听书、广告奖励、会员或支付链路。 规则按主机匹配，不按 URL 路径或进程匹配；若跳转到不同主机，按新主机独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项在安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`wtzw.com`、`www.wtzw.com`、`download.wtzw.com`、`cdn.wtzw.com`、`cdn-front-global.wtzw.com`、`www.qimao.com`、`zuozhe.qimao.com`、`cdn-front.qimao.com`、`weread.qq.com`、`fanqienovel.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `xiaoshuo.wtzw.com`, the Qimao app introduction hostname, gets this DIRECT-first selector. Every path on that host follows it, including the App Store privacy-policy link there. The separate Qimao literature and author sites, Android download host, and asset hosts are excluded. Install, sign-in, native reading, and payment flows were not tested.
