# 百度贴吧：公开入口分流依据

基线：`41acc4cdd0a671deff2292ebed7741adb905e7ca`。新增 `DOMAIN,tieba.baidu.com`，对应 `💬 百度贴吧` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id477927812)：确认百度贴吧 App，开发者网站及开发者隐私链接均指向 `tieba.baidu.com`。
- [百度贴吧客户端协议](https://tieba.baidu.com/tb/eula.html)：匿名访问返回同主机 HTTP 200，页面标题为「客户端百度贴吧协议」；HTML 引用另域 `tb1.bdstatic.com` 样式及脚本，未加载这些资源。
- [百度贴吧开发者网站](https://tieba.baidu.com/)：匿名访问本轮返回 HTTP 403 安全验证，不将此结果当作首页或论坛功能已验证。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

同主机全部路径（含开发者网站、客户端协议和 App Store 所列隐私页面请求）随组。另域静态素材、百度登录和其他百度产品不另纳入。匿名访问首页遇到安全验证，未尝试绕过；未验证论坛浏览、发帖、登录、下载或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`baidu.com`、`www.baidu.com`、`tb1.bdstatic.com`、`passport.baidu.com`、`wappass.baidu.com`、`tiebapic.baidu.com`、`map.baidu.com`、`pan.baidu.com`、`aiqicha.baidu.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `tieba.baidu.com` gets a DIRECT-first selector. All paths on that host, including requests to the linked developer site and same-host client agreement and privacy page, follow it. The separate asset host `tb1.bdstatic.com` and other Baidu services keep their routes. An anonymous homepage request met a security challenge; forum browsing, sign-in, posting, downloads and app traffic were not tested.
