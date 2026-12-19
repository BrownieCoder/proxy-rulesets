# 驾考宝典：公开入口分流依据

基线：`82a5a91cde6455cfe6a5e975acb96931016d091a`。新增 `DOMAIN,www.jiakaobaodian.com` → `🚗 驾考宝典`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id491024740)：驾考宝典主版，开发者为武汉木仓科技股份有限公司；产品说明明确列出 `www.jiakaobaodian.com`，结构化开发者链接为裸域 `jiakaobaodian.com`，隐私链接另在 `laofuzi.kakamobi.com`。
- [驾考宝典官网](https://www.jiakaobaodian.com/)：匿名响应 HTTP 200，公开页面显示驾考宝典品牌及驾考、驾校入口。HTML 声明 `m.jiakaobaodian.com` 移动导航、木仓及第三方脚本/图片（仅检查声明）。
- 商店裸域开发者链接的匿名 HTTPS 请求未通过证书主机校验；未绕过验证、不声称裸域跳转到 www，也未确认隐私政策全文。www 主机的依据为商店说明与独立可读的公开官网。

- 官网导航列出 `sass-shop.jiakaobaodian.com/runtu/` 驾校入驻，匿名初始请求 HTTP 302 至 `saas-shop.jiakaobaodian.com/runtu/`（不同拼写）；另声明 `qiye.jiakaobaodian.com`、`sun.jiakaobaodian.com`、`edu.jiakaobaodian.com` 的驾校、计时及远程教育入口。页脚声明同主机 `/legal/?index=0`、`/legal/?index=3`、`/legal/?index=5`；未验证政策全文或业务功能。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组，包括同主机练习、报名、计算器、`/legal/` 法律声明入口及可能存在的账号或表单。商店所列 `laofuzi.kakamobi.com` 隐私入口在另域；驾校入驻从 `sass-shop.jiakaobaodian.com` 跳至 `saas-shop.jiakaobaodian.com`，两段均保留独立路由；企业版、计时、远程教育、裸域、移动站及素材也独立匹配；`webapi.amap.com` 仍走高德地图，`cdn.bootcdn.net` 仍走 Final。未练习、输入手机号、提交表单、登录、付费、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`jiakaobaodian.com`、`m.jiakaobaodian.com`、`laofuzi.kakamobi.com`、`web-resource.mucang.cn`、`cstaticdun.126.net`、`webapi.amap.com`、`cdn.bootcdn.net`、`jiaxiaozhijia.image.mucang.cn`、`jiaxiaozhijia.mc-cdn.cn`、`sass-shop.jiakaobaodian.com`、`saas-shop.jiakaobaodian.com`、`qiye.jiakaobaodian.com`、`sun.jiakaobaodian.com`、`edu.jiakaobaodian.com`。排除主机来自商店开发者/隐私链接、公开官网导航与脚本/素材标签；裸域证书限制如上，未加载任何素材。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.jiakaobaodian.com` and all its paths are covered, including practice, enrollment, budget, `/legal/` notices and any account or form paths on that host. The store-listed privacy host `laofuzi.kakamobi.com` is separate. The driving-school enrollment entry on `sass-shop.jiakaobaodian.com` redirects to `saas-shop.jiakaobaodian.com`; both hosts retain their routes, as do the enterprise, timing, remote-education, bare-domain, mobile and asset hosts; `webapi.amap.com` remains Amap and `cdn.bootcdn.net` remains Final. No exercise, phone-number input, form submission, sign-in, payment, downloads or native traffic were tested.
