# 小猿搜题：公开入口分流依据

基线：`82a5a91cde6455cfe6a5e975acb96931016d091a`。新增 `DOMAIN,www.yuansouti.com` → `📚 小猿搜题`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id906995758)：小猿搜题，开发者为 Beijing Yuanli Science and Technology Co., Ltd.；未列开发者网站，所列隐私链接及产品说明的会员协议均位于 `xyst.yuanfudao.com`。
- [小猿搜题官网](https://www.yuansouti.com/)：匿名 HTTP 200，HTML 标题指明小猿搜题；公开 HTML 声明 `solar.fbcontent.cn` 脚本/素材与 `beian.miit.gov.cn` 备案链接，未加载素材。
- [历史公开隐私协议](https://www.yuansouti.com/common/user-privacy-xyst/20190501)：匿名公开页面明确列出小猿搜题网站及 iOS、Android 产品；该历史版本列示的公司不等同于当前商店开发者，不将其当作现行政策。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅此主机全部路径随组，包括历史公开协议与可能存在的账号、学习功能路径。另域当前商店隐私、会员协议、资源和其他教育服务保留原路由；`apps.apple.com` 仍走 Apple，`www.zybang.com` 仍走作业帮。未搜题、拍照、上传、批改、登录、购买、下载或实测原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`xyst.yuanfudao.com`、`solar.fbcontent.cn`、`beian.miit.gov.cn`、`apps.apple.com`、`yuansouti.com`、`www.yuanfudao.com`、`www.yuantiku.com`、`www.zybang.com`。`xyst.yuanfudao.com`、`solar.fbcontent.cn`、`beian.miit.gov.cn` 有商店或公开页面声明；`apps.apple.com` 为商店来源对照；其余裸域、同品牌生态与同行主机为额外边界探针，不宣称官网曾请求它们。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.yuansouti.com` and all its paths, including the historical policy and any same-host account or learning functionality, are covered. The store-listed policy and membership domain, separate assets and other education services retain their routes. `apps.apple.com` remains Apple; `www.zybang.com` remains Zuoyebang. No questions, photos, uploads, grading, sign-in, purchases, downloads or native traffic were tested.
