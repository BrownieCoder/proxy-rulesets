# 财联社：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.cls.cn` → `📈 财联社`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id958017075)：财联社。开发者网站链接直接指向 `https://www.cls.cn`；[商店列出的另域隐私政策](https://image.cls.cn/html/privilege/privacy_policy.html) 匿名 GET HTTP 200，可见财联社及 APP 字样，正文静态标签声明 `open.weixin.qq.com`、`m.weibo.cn`、`developer.huawei.com`，只作为另域链接依据。
- 2026-12-28 匿名 GET [财联社官网](https://www.cls.cn/) HTTP 200、无 Location，标题为「财联社-主流财经新闻集团和财经通讯社-cls.cn」。`https://cls.cn/` 返回 HTTP 301 至 `https://www.cls.cn/`，仅记录首跳。
- 官网首页静态 href/src 声明 `cdnjs.cls.cn`、`wwwjs.cls.cn`、`fisbaobei.ifcert.cn`、`www.zhipin.com`、`www.shjbzx.cn`、`beian.miit.gov.cn`、`www.beian.gov.cn`。只读取公开 HTML 和上述明确观测的状态，不执行脚本、不请求静态资源，不进入链接内的业务流程。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确主机 `www.cls.cn` 的全部路径随组，包括同主机财经资讯及可能存在的电报、行情、用户和会员入口，并非原生 App 专属。裸域 `cls.cn` 首跳保持原策略，重定向至 www 后才进入本组。另域隐私、共享资源、招聘、备案、举报与第三方平台入口保持独立匹配。`www.zhipin.com` 仍走 BOSS 直聘，`fisbaobei.ifcert.cn` 仍由 Privacy 拒绝。未登录、进入具体业务、订阅、下单、支付、下载或实测原生流量，不保证内容或服务可用。 www 主机随组，另域移动站、跳转、活动和图片入口保持独立匹配，`img.cls.cn` 与 `image.cls.cn` 是不同主机。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [财联社官网](https://www.cls.cn/)。官网 meta 声明移动站 m.cls.cn，预置数据中的 `jump_url` 与 `active_url` 分别列出 iav.cailianpress.com、api3.cls.cn，图片字段另含 img.cls.cn、image.cailianpress.com。保留原有 `image.cls.cn` 对照。未执行跳转、调用接口或请求图片。

新增排除对照（5 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`m.cls.cn`、`iav.cailianpress.com`、`api3.cls.cn`、`img.cls.cn`、`image.cailianpress.com`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`cls.cn`、`image.cls.cn`、`cdnjs.cls.cn`、`wwwjs.cls.cn`、`www.shjbzx.cn`、`beian.miit.gov.cn`、`www.beian.gov.cn`、`open.weixin.qq.com`、`m.weibo.cn`、`developer.huawei.com`。
- `Privacy → REJECT`：`fisbaobei.ifcert.cn`。
- `BossZhipin → 💼 BOSS直聘`：`www.zhipin.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact public host `www.cls.cn` and all its paths are covered, including financial news and possible alerts, market data, account and membership pages; it is not App-exclusive. The bare host retains its route before redirecting to www. Separate privacy, shared asset, recruitment, registration, reporting and third-party platform hosts keep their existing routes. `www.zhipin.com` stays on BOSS Zhipin and `fisbaobei.ifcert.cn` is still rejected by Privacy. No sign-in, business transactions, subscriptions, orders, payments, downloads or native App traffic were tested. The www host matches this group. Separate mobile, jump, campaign and image hosts retain their routes; `img.cls.cn` and `image.cls.cn` are different hosts. No links, APIs or media were executed or fetched. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
