# 猿辅导：公开入口分流依据

基线：`a23fe4450213c21836824f1e606c873b29111b17`。新增 `DOMAIN,www.yuanfudao.com` → `📚 猿辅导`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id974568444)：猿辅导主 App（非 HD 版），开发者/提供者为北京猿辅导线上学科培训学校。未列开发者网站；商店隐私入口为 [m.yuanfudao.com](https://m.yuanfudao.com/mkt/1037615)，索引标题对应猿辅导隐私政策，未取得可读正文，另域不纳入。
- [猿辅导官网](https://www.yuanfudao.com/) 于 2026-12-22 匿名 GET 返回 HTTP 200、无跳转，标题明确猿辅导并有在线教育及集团产品介绍；`https://yuanfudao.com/` 返回 HTTP 301 至 www。
- 官网静态导航链接声明 `www.yuanfudaosuyang.com`、`www.yuansouti.com`、`banmaaike.com`、`xiaoyuankousuan.com`，证照链接声明 `m.yuanfudao.com`，脚本、样式、图片标签声明 `yfdpc.fbcontent.cn`、`mkta.fbcontent.cn`；未执行脚本或加载资源。

- [同主机官方客户端下载介绍](https://www.yuanfudao.com/info/download) 于 2026-12-22 匿名 GET HTTP 200、无跳转；静态下载 href 声明 Windows、Mac、Android 安装包指向 `apphub.fbcontent.cn`，iPhone/iPad 商店链接指向 `itunes.apple.com`，含主 App 与 HD 版标识。官网首页匿名 GET HTTP 200，另有猿编程 `www.ybccode.com` 和海豚 AI 学 `www.haitunzixi.com` 的明确产品导航。只核对 HTML 声明，未下载、登录或进入课程。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官网精确主机全部路径随组，包括集团多产品、同主机客户端下载介绍及可能存在的账号、课程等路径，非主 App 专属主机。裸域 `yuanfudao.com` 初始请求保持原路由，跳转落地 www 后进入新组；另域商店隐私、素养课、斑马、小猿口算、猿编程、海豚 AI 学、另域安装包与素材独立匹配，`itunes.apple.com` 仍走 Apple，`www.yuansouti.com` 仍走小猿搜题组，`www.yuanfudaosuyang.com` 仍走 Final。未登录、上课、报名、付款、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`m.yuanfudao.com`、`www.yuanfudaosuyang.com`、`www.yuansouti.com`、`banmaaike.com`、`xiaoyuankousuan.com`、`yfdpc.fbcontent.cn`、`mkta.fbcontent.cn`、`yuanfudao.com`、`www.ybccode.com`、`www.haitunzixi.com`、`apphub.fbcontent.cn`、`itunes.apple.com`。`yuanfudao.com` 为实测裸域跳转首跳；`m.yuanfudao.com` 为商店隐私及官网证照主机；其余为官网产品导航和素材静态声明。新增猿编程、海豚 AI 学来自首页导航，安装包及 Apple 商店主机来自同主机下载介绍页的静态 href；前三个保持 ChinaMax，`itunes.apple.com` 保持 Apple。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.yuanfudao.com` and all its paths are covered, including on-host group product descriptions, on-host download introduction and possible account or course paths; it is not exclusive to the main App. The bare host retains its route before redirecting to www. Separate policy, asset, related-product and installer hosts retain their routes; the Apple App Store host remains Apple, and XiaoyuanSouti retains its existing policy. Sign-in, lessons, enrolment, payment, downloads and native App traffic were not tested.
