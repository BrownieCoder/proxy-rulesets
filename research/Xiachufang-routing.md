# 下厨房：公开入口分流依据

基线：`a8398763bbaabf4490e59e826cc827804eacaaea`。新增 `DOMAIN,www.xiachufang.com`，对应 `🍳 下厨房` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id460979760)：确认下厨房 App，开发者网站和隐私政策链接均使用 `www.xiachufang.com`。
- [下厨房官网](https://www.xiachufang.com/)：匿名访问同主机返回 HTTP 200、标题为「下厨房」。HTML 引用移动替代页 `m.xiachufang.com`，以及 `i2.chuimg.com` 的图片、`sv2.chuimg.com` 的脚本和 `s.chuimg.com` 的资源；未加载这些资源。
- [下厨房公开隐私政策](https://www.xiachufang.com/privacy_policy/)：匿名访问同主机返回 HTTP 200，公开政策说明适用于下厨房网站与 App，并引用另域 `m.xiachufang.com`；不以此推断全部 App 流量。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅官网主机的全部路径随组，包括菜谱网页和同主机隐私政策请求。移动站、另域图片和脚本、第三方登录或其他服务主机不另纳入。未实测登录、发布、订阅、付款或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`xiachufang.com`、`m.xiachufang.com`、`blog.xiachufang.com`、`i2.chuimg.com`、`s.chuimg.com`、`sv2.chuimg.com`、`dup.baidustatic.com`、`site.douban.com`、`www.douban.com`、`xiachufang.jobs.feishu.cn` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.xiachufang.com` gets a DIRECT-first selector. All requests to that host, including recipe pages and its linked privacy policy, follow the group. The mobile site, separate images and scripts, and other hosts keep their existing routes. Sign-in, publishing, subscriptions, payment and native-app traffic were not tested.
