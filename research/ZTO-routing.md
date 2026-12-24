# 中通快递：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.zto.com` → `📦 中通快递`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store：中通快递](https://apps.apple.com/cn/app/id713517954)：商店明确标注为中通官方出品，开发者网站指向 `www.zto.com`，开发者隐私政策指向另域 `yundadan-im-extend.zto.com`。
- 2026-12-28 匿名 GET [中通快递公开官网](https://www.zto.com/) 返回 HTTP 200，无 Location，标题为“中通快递”。官网首页显示“中通快递APP”介绍，域名与商店开发者网站一致。另行匿名 GET 裸域 `zto.com` HTTPS 根页返回 HTTP 301 至 `www.zto.com`，只记录首跳；初始主机保持原路由，跳转请求按落地主机重新匹配。
- 官网首页静态 href/src 实际声明的部分另域导航或资源主机：`api.map.baidu.com`、`beian.miit.gov.cn`、`cdn.dingxiang-inc.com`、`en.zto.com`、`fscdn.zto.com`、`hm.baidu.com`、`res.wx.qq.com`、`tuxi.com`、`www.zto-airlines.com`、`www.zto56.com`、`www.ztocc.com`、`www.ztocwst.com`、`www.ztofinance.com`、`www.ztoglobal.com`、`www.ztopay.com.cn`、`ztozy.com`。`yundadan-im-extend.zto.com` 来自商店开发者隐私声明；`apps.apple.com` 为商店本身。仅核对公开 HTML 和首跳状态，不加载资源、执行脚本或进入业务链接，不将页面声明推断为客户端实际依赖。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

官网精确主机全部路径随组，非原生 App 专属。裸域 `zto.com` 首跳保持原路由，落地 www 后进入新组。另域英文站、集团其他业务、静态资源、开发者隐私政策及共享地图与微信资源独立匹配。未输入运单号、查询包裹、寄件、登录或支付。未下载客户端或实测原生流量，不保证业务可用。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`zto.com`、`beian.miit.gov.cn`、`cdn.dingxiang-inc.com`、`en.zto.com`、`fscdn.zto.com`、`res.wx.qq.com`、`tuxi.com`、`www.zto56.com`、`www.ztoglobal.com`、`www.ztopay.com.cn`、`yundadan-im-extend.zto.com`。
- `BaiduMap → 🗺️ 百度地图`：`api.map.baidu.com`。
- `Privacy → REJECT`：`hm.baidu.com`。
- `MATCH → 🧭 Final`：`www.zto-airlines.com`、`www.ztocc.com`、`www.ztocwst.com`、`www.ztofinance.com`、`ztozy.com`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact `www.zto.com` website host is covered across all paths, not the entire native App. The bare host retains its route before the redirect lands on www. The ZTO Express website covers public logistics and App information. Separate English, group-business, static-asset, privacy, mapping and WeChat hosts retain their routes. No tracking number, shipment, sign-in or payment was submitted. No client download or native traffic was tested. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
