# QQ阅读：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,book.qq.com` → `📚 QQ阅读`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id487608658)：QQ阅读条目所列隐私入口在 `ih5.reader.qq.com`，描述中的协议使用 `yuedu.reader.qq.com`；不把它们当作官网主机。
- [QQ阅读公开门户](https://book.qq.com/)：匿名 HTTP 200，页面以 QQ 阅读品牌展示；公开 HTML 声明 `write.qq.com`、`help.yuewen.com`、`jubao.yuewen.com` 以及另域图片或登录素材等引用，未加载或访问业务页面。

- [阅文 QQ 阅读产品介绍](https://www.yuewen.com/app?type=appqq)：门户手机版导航实际指向另域 `www.yuewen.com`；只核对公开介绍，不访问下载入口。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网主机全部路径随组；另域账号、阅文写作、客服、素材、商店协议及阅文手机版产品介绍页保持原路由。未打开作品、登录、购买、下载或实测原生 App 流量，不等同于 QQ 书城或付费体系。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`ih5.reader.qq.com`、`yuedu.reader.qq.com`、`ubook.reader.qq.com`、`write.qq.com`、`help.yuewen.com`、`jubao.yuewen.com`、`ywloginstatic.yuewen.com`、`wbook.qq.com`、`www.yuewen.com`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `book.qq.com` and its paths are covered. Separate account, writer, support, asset and agreement hosts, including the mobile product introduction on `www.yuewen.com`, retain their routes. No books, sign-in, purchases, downloads or native traffic were tested. This is not a statement about the QQ bookstore or payment system.
