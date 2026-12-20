# 讯飞听见：公开入口分流依据

基线：`db02f624276f5935b5b629af8cb285eb1e58b7b2`。新增 `DOMAIN,www.iflyrec.com` → `🎙️ 讯飞听见`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1269000865)：讯飞听见 iOS 主版（非 Mac 版），开发者安徽听见科技有限公司；开发者网站实际为 `www.iflyrec.com`，商店所列隐私政策另在 `static.iflyrec.com`，续费说明使用 `m.iflyrec.com`。
- [讯飞听见官网](https://www.iflyrec.com/)：匿名 HTTP 200，页面标题明确录音转写产品，但同一网站也是含办公、企业与翻译产品的智慧办公 SaaS 门户。静态导航指向 `huixie.iflyrec.com`、`meeting.iflyrec.com`、`www.iflytranslate.com`、`tongchuan.iflyrec.com` 与 `yizhi.iflyrec.com`；HTML 还声明 `hm.baidu.com`、`logconf.iflytek.com` 等脚本引用，未加载执行。
- [商店所列隐私政策](https://static.iflyrec.com/v1/iflyrectjpt/publicread01/privacyPolicy/xftjapp/productPrivacyPolicy.html)：匿名 HTTP 200，公开页面静态链接含 `m.iflyrec.com` 与 `account.xunfei.cn`；未访问账号功能。

- [官方音视频转写教程](https://www.iflyrec.com/helpCenter_features_xftj/helpCenter_features_xftj.html) 公开链接声明 `huiji.iflyrec.com/list` 工作台、`pro.iflyrec.com` 企业后台和 `iflyrec.com/home/` 入口。裸域根与 `/home/` 匿名初始请求均 HTTP 302 至 `www.iflyrec.com`；官网内联代码另声明 `bat.bing.com/bat.js`。只核对帮助、跳转与静态声明，未登录或调用服务。

证据用于确认此公开主机，不推断完整原生 App 流量。

## 作用与边界

官网精确主机全部路径随组，包括同机听见、企业办公、商城及可能存在的账号、音频上传或其他产品服务路径，非移动 App 专属主机。裸域 `iflyrec.com` 初始请求保持原路由，www 落地进入新组；另域实际工作台 `huiji.iflyrec.com`、企业后台 `pro.iflyrec.com`、写作、会议、翻译、同传、译制、政策、账号和脚本资源独立匹配。`www.iflytranslate.com` 仍走 Final，`hm.baidu.com` 与 `bat.bing.com` 仍由 Privacy 拒绝。未登录、录音、上传、转写、翻译、购买、下载或实测原生流量，不保证产品能力解锁。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`huixie.iflyrec.com`、`meeting.iflyrec.com`、`www.iflytranslate.com`、`tongchuan.iflyrec.com`、`yizhi.iflyrec.com`、`m.iflyrec.com`、`account.xunfei.cn`、`static.iflyrec.com`、`hm.baidu.com`、`logconf.iflytek.com`、`huiji.iflyrec.com`、`pro.iflyrec.com`、`iflyrec.com`、`bat.bing.com`。排除对照来自商店字段、公开隐私页、主页静态导航/脚本、公开帮助声明与裸域跳转；不推断已发生业务请求。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only `www.iflyrec.com` and all its paths are covered, including the same-host recording, business office, store and any account, audio-upload or other product paths; this is not an app-exclusive host. Initial bare-host `iflyrec.com` requests retain their route before redirecting to www. The separate workbench `huiji.iflyrec.com`, enterprise console `pro.iflyrec.com`, writing, meeting, translation, interpretation, policy, account and asset hosts retain their routes. `www.iflytranslate.com` remains Final; `hm.baidu.com` and `bat.bing.com` remain Privacy/REJECT. No sign-in, recording, uploads, transcription, translation, purchases, downloads or native traffic were tested.
