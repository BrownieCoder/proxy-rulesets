# 界面新闻：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.jiemian.com` → `🗞️ 界面新闻`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id930342070)：界面新闻。开发者网站指向 `http://www.jiemian.com`，匿名 GET 首跳 HTTP 301 至同主机 HTTPS。商店的[另一路径](https://www.jiemian.com/about/clause.html)为同主机隐私入口，本次匿名 GET HTTP 403，未获得政策正文，也未尝试绕过。
- 2026-12-28 匿名 GET [界面新闻官网](https://www.jiemian.com/) HTTP 200、无 Location，标题为「界面新闻-只服务于独立思考的人群-Jiemian.com」。`https://jiemian.com/` 返回 HTTP 301 至 `http://www.jiemian.com/`，仅记录首跳。
- 官网首页静态 href/src 声明 `a.jiemian.com`、`en.jiemian.com`、`img.jiemian.com`、`res.jiemian.com`、`news.qq.com`、`news.sohu.com`、`news.baidu.com`、`wallstreetcn.com`、`36kr.com`、`weibo.com`、`www.12377.cn`、`beian.miit.gov.cn`。只读取公开 HTML 和上述明确观测的状态，不执行脚本、不请求静态资源，不进入链接内的业务流程。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

仅精确主机 `www.jiemian.com` 的全部路径随组，包括同主机财经栏目、原创内容及可能存在的搜索、用户和会员入口，并非原生 App 专属。裸域 `jiemian.com` 首跳保持原策略，重定向至 www 后才进入本组。另域消息、英文版、图片、站点素材、友链媒体、社交与备案入口保持独立匹配。`news.qq.com` 仍走腾讯新闻，`weibo.com` 仍走微博。未登录、进入具体业务、订阅、下单、支付、下载或实测原生流量，不保证内容或服务可用。 账号入口与其他资讯站独立选路，东方财富、今日头条仍各走原组。`www.cls.cn` 在本 PR 单独验证时保持 ChinaMax；与 #186 同时启用时由财联社组接管，不进入界面组。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [界面新闻官网](https://www.jiemian.com/)。官网内联 `passport_url` 声明 passport.jiemian.com，实际导航另列 www.eastmoney.com、www.toutiao.com、www.cls.cn。后者也是 [财联社独立候选](https://github.com/BrownieCoder/proxy-rulesets/pull/186) 的精确入口。仅核对静态地址，未登录。

新增排除对照（4 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`passport.jiemian.com`、`www.cls.cn`。
- `EastMoney → 📈 东方财富`：`www.eastmoney.com`。
- `Toutiao → 📰 今日头条`：`www.toutiao.com`。

交叉核验（无合并）：`www.cls.cn` → #186 `📈 财联社`。仅在对应精确策略同时存在时才进入该组。当前排除断言只要求不进入本组，后续集成应以当时的 main 为准。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`jiemian.com`、`a.jiemian.com`、`en.jiemian.com`、`img.jiemian.com`、`res.jiemian.com`、`news.sohu.com`、`news.baidu.com`、`wallstreetcn.com`、`36kr.com`、`www.12377.cn`、`beian.miit.gov.cn`。
- `TencentNews → 📰 腾讯新闻`：`news.qq.com`。
- `Weibo → 🟠 微博`：`weibo.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

Only the exact public host `www.jiemian.com` and all its paths are covered, including financial sections, original reporting and possible search, account and membership pages; it is not App-exclusive. The bare host retains its route before redirecting to www. Separate message, English-language, image, site-asset, external media, social and registration hosts keep their existing routes. `news.qq.com` and `weibo.com` retain Tencent News and Weibo respectively. No sign-in, business transactions, subscriptions, orders, payments, downloads or native App traffic were tested. Sign-in and news links match independently. East Money and Toutiao keep their groups. `www.cls.cn` retains ChinaMax in this PR alone and goes to the Cailian Press group when #186 is also enabled, never Jiemian. No sign-in was attempted. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
