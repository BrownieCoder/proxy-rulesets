# 航旅纵横：公开入口分流依据

基线：`85899a4adcf21d02f289a00bd40f033c691cdd4d`。新增 `DOMAIN,www.umetrip.com`，对应 `🛫 航旅纵横` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id480161784)：确认航旅纵横和发行方，隐私链接为 `www.umetrip.com`，开发者网站为别域 `www.umetrip.com.cn`。
- [航旅纵横公开隐私声明](https://www.umetrip.com/web/license.html)：同主机声明标明航旅纵横软件和所属公司；用于证明主机归属，不据此判断最新政策。
- [航旅纵横公开入口](https://www.umetrip.com/)：本轮匿名获取的根页声明导航目的地为 `www.umetrip.com.cn`；未在客户端验证该导航或后续链路。
- [中航信移动产品与企业网站](https://www.umetrip.com.cn/)：可独立查看的另一主机，包含产品和企业内容，不随本规则。

证据支持公开主机的归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机全部路径（含 App Store 所列公开隐私声明和根页请求）均随组。企业与产品网站 `www.umetrip.com.cn`、静态资源和其他账号或业务主机不另纳入。未验证页面声明的导航实际发生、下载、登录、值机、订票或支付链路。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机跳转独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`umetrip.com`、`www.umetrip.com.cn`、`umetrip.com.cn`、`static.umetrip.com`、`www.travelsky.com`、`www.travelsky.com.cn`、`www.variflight.com`、`www.ctrip.com`、`www.qunar.com`、`www.12306.cn` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.umetrip.com` gets a DIRECT-first selector for its public policy and entry pages. The developer website `www.umetrip.com.cn` and other hosts retain their existing routes. The root page's declared navigation, downloads, native-app behavior, check-in and payment were not tested.
