# 学习强国：公开入口分流依据

基线：`82a5a91cde6455cfe6a5e975acb96931016d091a`。新增 `DOMAIN,www.xuexi.cn` → `📖 学习强国`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1426355645)：学习强国官方客户端条目，开发者为 The Publicity and Public Opinion Research Center；产品介绍明确说明内容与 `www.xuexi.cn` 网站同步，未列结构化开发者网站。
- [学习强国官网](https://www.xuexi.cn/)：匿名请求 HTTP 200、无主机跳转，HTML 标题对应学习强国，但仅取得静态壳；`bootcdn.xuexi.cn` 与 `long-term-cache.xuexi.cn` 为公开 HTML 的连接/脚本声明，未加载或执行。
- [商店所列隐私入口](https://h5.xuexi.cn/page/protection-policy/index.html)：公开网页入口跳转至 `im-pages.xuexi.cn`，本次未取得可读正文，不声称验证完整隐私政策。

- [公开登录入口](https://login.xuexi.cn/login/)、[客户端公开介绍](https://article.xuexi.cn/open/download/index.html?toUpdate=0) 与 [开放平台](https://open.xuexi.cn/) 位于三个独立主机；只核对公开入口和可检索页面标识，登录页未取得可读正文，未执行登录、下载或开放平台业务。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅官网主机全部路径随组，包括潜在的文章、课程、账号及其他同主机入口。另域政策入口及落地页、资源主机，以及独立登录 `login.xuexi.cn`、内容/客户端介绍 `article.xuexi.cn`、开放平台 `open.xuexi.cn` 和其他教育服务独立匹配；未登录、答题、获取积分、播放、提交信息、下载或实测原生流量。官网匿名响应仅取得静态壳，不代表实际功能可用。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`h5.xuexi.cn`、`im-pages.xuexi.cn`、`bootcdn.xuexi.cn`、`long-term-cache.xuexi.cn`、`xuexi.cn`、`apps.apple.com`、`www.zybang.com`、`login.xuexi.cn`、`article.xuexi.cn`、`open.xuexi.cn`。`h5.xuexi.cn`、`im-pages.xuexi.cn`、`bootcdn.xuexi.cn` 与 `long-term-cache.xuexi.cn` 来自商店隐私链接、跳转和官网静态声明；`login.xuexi.cn`、`article.xuexi.cn`、`open.xuexi.cn` 为另域公开入口对照；裸域及作业帮为额外边界探针，`apps.apple.com` 为商店来源对照，均不称为官网实际调用。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.xuexi.cn` and all its paths are covered, including any on-host article, course, account or other service paths. Separate policy entry and destination, resource hosts, login (`login.xuexi.cn`), content/client introduction (`article.xuexi.cn`), open platform (`open.xuexi.cn`) and other education services retain their routes. The anonymous homepage returned a static shell; sign-in, quizzes, points, playback, submissions, downloads and native traffic were not tested.
