# 快看漫画：公开入口分流依据

基线：`a8398763bbaabf4490e59e826cc827804eacaaea`。新增 `DOMAIN,www.kuaikanmanhua.com`，对应 `📖 快看漫画` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [快看漫画官网](https://www.kuaikanmanhua.com/)：匿名访问同主机返回 HTTP 200，可见快看漫画和分类、榜单等入口。HTML 引用 `static3w.kuaikanmanhua.com` 资源及 `f2.kkmh.com`、`hs1-f2.v3mh.com` 图片，并链接另域营销网站 `h5.kuaikanmanhua.com` 和 `houyi.kkmh.com`；未加载这些资源。
- [快看用户协议](https://www.kuaikanmanhua.com/webs/agreement)：官网链接到同主机的用户协议，协议说明快看网站和 App。用于确认公开入口归属，不证明客户端流量。
- [快看官方帮助](https://www.kuaikanmanhua.com/webs/help)：同主机帮助页明确介绍快看漫画移动 App 与其开发主体。本组以官网和官方协议为依据，不声称核对了当前商店上架或客户端安装。
- [快看服务协议](https://www.kuaikanmanhua.com/anim/protocol2.html)列出网站裸域 `kkmh.com`。对[移动入口](https://m.kuaikanmanhua.com/)的桌面浏览器标识匿名请求收到 HTTP 302，目标主机是 `www.kuaikanmanhua.com`；移动浏览器标识的一次请求则直接收到 HTTP 200。未跟随桌面样本声明的 HTTP 跳转，也不假定所有客户端都会跳转。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅官网主机的全部路径随组，包括榜单、分类、用户协议和同主机请求。`kkmh.com` 和移动入口 `m.kuaikanmanhua.com` 不随组；若移动入口跳转到官网，发往官网主机的后续请求才进入快看漫画组。另域图片、脚本样式、营销和其他服务主机不另纳入。未实测登录、付费阅读、会员、购买或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`kuaikanmanhua.com`、`kkmh.com`、`m.kuaikanmanhua.com`、`static3w.kuaikanmanhua.com`、`h5.kuaikanmanhua.com`、`houyi.kkmh.com`、`f2.kkmh.com`、`tn1-f2.kkmh.com`、`hs1-f2.v3mh.com`、`www.bilibili.com`、`www.qidian.com`、`ac.qq.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.kuaikanmanhua.com` gets a DIRECT-first selector. All paths on that host follow it, including public comic listings and the user agreement. `kkmh.com`, the mobile entry `m.kuaikanmanhua.com`, and other asset and marketing hosts keep their existing routes. If the mobile entry redirects to the desktop host, only the subsequent request to that host uses the Kuaikan group. We observed a redirect for one desktop user agent, not for the mobile sample. Sign-in, paid reading, subscriptions, purchasing and native-app traffic were not tested.
