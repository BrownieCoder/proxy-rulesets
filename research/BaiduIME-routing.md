# 百度输入法：公开入口分流依据

基线：`f48b7e4dafe7545cfacdcecd299dfe50682787e3`。新增 `DOMAIN,srf.baidu.com` → `⌨️ 百度输入法`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id916139408)：百度输入法条目的开发者网站使用 `srf.baidu.com/ios`，匿名同主机跳转；所列隐私入口也在 `srf.baidu.com`。
- [百度输入法官网](https://srf.baidu.com/)：匿名根请求 302 到同主机 `/default/`，落地 HTTP 200；页面内联声明 `hm.baidu.com`，没有执行。另一个入口 `shurufa.baidu.com` 独立匹配。
- [百度输入法公开隐私页](https://srf.baidu.com/privacy/index.html)：同主机的公开政策提到 `privacy.baidu.com`、`wiki.connect.qq.com`、`support.weixin.qq.com` 等别域；仅核对政策说明及链接，不代表认证调用。

- 同一公开隐私页列出三家运营商政策链接：`wap.cmpassport.com`、`e.189.cn`、`msv6.wosms.cn`。仅核对公开链接，不推断手机号认证调用。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

仅商店指向的官网主机全部路径随组，包括同主机隐私页。另一个官网入口、共享资源及政策中列出的其他服务保持原路由；`wap.cmpassport.com` 仍被 Privacy 拒绝，`e.189.cn` 与 `msv6.wosms.cn` 仍走 ChinaMax。未输入文本、使用语音或词库、登录、下载或测量原生流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照（并非都由入口页面引用）：`shurufa.baidu.com`、`privacy.baidu.com`、`www.baidu.com`、`hm.baidu.com`、`wiki.connect.qq.com`、`support.weixin.qq.com`、`open.weibo.com`、`wap.cmpassport.com`、`e.189.cn`、`msv6.wosms.cn`。另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `srf.baidu.com` and its paths, including same-host policy pages, are covered. The alternate entry, shared assets and other service hosts mentioned in the policy retain their routes: `wap.cmpassport.com` remains Privacy/REJECT, while `e.189.cn` and `msv6.wosms.cn` remain ChinaMax. Public policy links do not establish actual phone authentication traffic. Text input, speech, dictionaries, sign-in, downloads and native traffic were not tested.
