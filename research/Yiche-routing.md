# 易车：公开入口分流依据

基线：`a23fe4450213c21836824f1e606c873b29111b17`。新增 `DOMAIN,www.yiche.com` → `🚗 易车`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id384399758)：易车主 App（非汽车报价独立 App），开发者为 Beijing Bitauto Internet Information Co., Ltd.；未列开发者网站；[商店隐私入口](https://i.m.yiche.com/AuthenService/Register/PrivacyPolicy.html?from=app) 匿名返回 HTTP 301 至 [易车隐私政策](https://h5mp.yiche.com/privacy-agreement/index.html?from=app)，公开正文明确易车 App，另域不纳入。
- [易车官网](https://www.yiche.com/) 于 2026-12-22 匿名 GET 返回 HTTP 200、无跳转，裸域 `https://yiche.com/` 返回 HTTP 301 至 www。官网移动应用导航指向 `app.yiche.com`；[易车 App 介绍](https://app.yiche.com/yiche/) 匿名 GET HTTP 200，明确易车 App 及其汽车服务用途；未点击下载或扫码，页面未证明直接 App Store ID 互链。
- 官网静态导航声明 `m.yiche.com`、`i.yiche.com`、`car.yiche.com`、`v.yiche.com`、`news.yiche.com`、`baa.yiche.com`、`www.bitauto.com`，资源声明 `image.bitautoimg.com`、`static1.bitautoimg.com`；未加载素材或访问其他业务页面。

- [官方网站地图](https://www.yiche.com/map/map.shtml) 与官网根地址于 2026-12-22 匿名 GET 均 HTTP 200、无跳转；两页 HTML 静态导航明确列出报价 `price.yiche.com`、经销商 `dealer.yiche.com`、降价 `jiangjia.yiche.com`、裸车价 `luochejia.yiche.com`、香港站 `www.bitauto.hk` 和马来西亚站 `www.bitauto.my`。仅核对链接，未访问目的地主机、报价详情或交易。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官网精确主机全部路径随组，包括同主机资讯、促销、车型和可能存在的账号或购车相关路径，非移动 App 专属主机。裸域 `yiche.com` 初始请求保持原路由，跳转落地 www 后进入新组；另域 App 介绍、手机站、账户、车型、视频、资讯、社区、报价、经销商、降价、裸车价及国际/香港/马来西亚站、隐私协议首跳和落地以及素材分开匹配，`www.bitauto.hk` 与 `www.bitauto.my` 仍走 Final，汽车之家与懂车帝仍走原组。未登录、询价、购车、购买、提交表单、下载或实测原生流量，不保证报价与交易功能可用。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`yiche.com`、`app.yiche.com`、`m.yiche.com`、`i.yiche.com`、`car.yiche.com`、`v.yiche.com`、`news.yiche.com`、`baa.yiche.com`、`www.bitauto.com`、`i.m.yiche.com`、`h5mp.yiche.com`、`image.bitautoimg.com`、`static1.bitautoimg.com`、`www.autohome.com.cn`、`www.dongchedi.com`、`price.yiche.com`、`dealer.yiche.com`、`jiangjia.yiche.com`、`luochejia.yiche.com`、`www.bitauto.hk`、`www.bitauto.my`。`yiche.com` 为实测裸域跳转首跳；移动应用、手机站等来自官网导航，`i.m.yiche.com` 与 `h5mp.yiche.com` 来自商店隐私入口及落地；素材来自静态资源声明，`www.autohome.com.cn` 与 `www.dongchedi.com` 为同类既有服务隔离对照。新增六个另域均来自官网与网站地图的静态导航，前四个易车子域保持 ChinaMax，两个地区站保持 Final。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.yiche.com` and all its paths, including on-host public car information, promotions and possible account or car-shopping paths, are covered. The bare host retains its route before redirecting to www. Separate mobile App introduction, account, model, media, news, community, quote, dealer, price-drop, bare-car-price, international, policy and asset hosts retain their routes; the four domestic quote/dealer-related subdomains remain ChinaMax, and the Hong Kong and Malaysia sites remain Final. Autohome and Dongchedi remain in their existing policies. Static navigation links only were inspected. Sign-in, quotes, purchases, form submissions, downloads and native App traffic were not tested.
