# 得到：公开入口分流依据

基线：`41acc4cdd0a671deff2292ebed7741adb905e7ca`。新增 `DOMAIN,www.dedao.cn`，对应 `📚 得到` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1016323413)：确认得到 App，开发者网站指向 `www.dedao.cn`，应用介绍中的学习圈协议地址也使用该主机。
- [得到开发者网站](https://www.dedao.cn/)：匿名访问返回同主机 HTTP 200；HTML 为脚本入口，引用 `imgcdn.umiwi.com` 的样式和脚本，也声明另域 `staticcdn.igetget.com`、`piccdn.igetget.com`、`cdn2.luojilab.com` 的 DNS 预取提示，不代表已请求这些主机；不据此声明页面渲染或课程功能已验证。
- [App Store 所列隐私入口](https://m.igetget.com/agreement)：该链接本次匿名访问最终落到另域 `imgcdn-1.umiwi.com`，落地标题为「得到服务使用协议」；不据此认定该页面提供隐私政策正文。两域均保持旧路由。
- 落地 HTML 的 `rel=icon` 指向另域 `piccdn2.umiwi.com`；仅核对引用，未下载图标。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

App Store 所列开发者网站和同主机的全部路径随组。另域协议、静态资源、账户及其他业务主机不另纳入。开发者站本次只验证 HTTP 响应及 HTML 引用，未验证课程渲染或播放、登录、订阅、支付或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`dedao.cn`、`m.igetget.com`、`imgcdn-1.umiwi.com`、`piccdn2.umiwi.com`、`zt.igetget.com`、`imgcdn.umiwi.com`、`staticcdn.igetget.com`、`piccdn.igetget.com`、`cdn2.luojilab.com`、`www.icourse163.org`、`weread.qq.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.dedao.cn`, the listed developer website host, gets a DIRECT-first selector. All paths there follow this group. The separately linked agreement and asset hosts, including `piccdn2.umiwi.com` declared by the agreement page for its icon, keep their own routes. We observed the public HTML shell, not rendered courses, sign-in, subscriptions, playback, payment or native-app behavior.
