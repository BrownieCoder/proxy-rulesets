# 百词斩：公开入口分流依据

基线：`1556733af715a47c71b32d90ba8d7d30b1421cac`。新增 `DOMAIN,www.baicizhan.com`，对应 `📖 百词斩` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id557545298)：所列开发者网站为 `www.baicizhan.com`；隐私政策使用 `passport.baicizhan.com`，产品介绍中的会员协议使用 `learn.baicizhan.com`。
- [百词斩官网](https://www.baicizhan.com/)：匿名读取同主机 HTTP 200。公开产品介绍页的 HTML 引用了 `7n.bczcdn.com` 和 `vol-v6.bczcdn.com` 的资源，也含另域产品链接；未加载素材或下载。
- [百词斩用户服务协议](https://passport.baicizhan.com/privacy/agreement.html)：另域公开协议说明百词斩网站与客户端的关系；协议本身不随新组。
- 百词斩官网的公开页脚把商务合作链接指向 `jinshuju.com`，把官方微博链接指向 `weibo.com`。只核对链接，未访问表单或微博页面。

官方资料与匿名观察支持公开主机归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

官网主机全部路径随组，包括同主机的产品介绍和其他公开页面请求。另域用户协议、隐私政策、会员服务、素材、活动、其他产品、商务合作及官方微博不随组。离线对照中 `jinshuju.com` 仍由 ChinaMax 匹配，`weibo.com` 仍由原有微博规则匹配。未登录、下载、同步学习记录、上课、购买会员或实测原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`baicizhan.com`、`passport.baicizhan.com`、`learn.baicizhan.com`、`7n.bczcdn.com`、`vol-v6.bczcdn.com`、`activity.baicizhan.com`、`company.baicizhan.com`、`danciji.baicizhan.com`、`reading.baicizhan.com`、`pie.baicizhan.com`、`jinshuju.com`、`weibo.com`、`www.zybang.com`、`www.icourse163.org` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the public website host `www.baicizhan.com` is covered, including its on-host product information and all other paths on that host. Off-host account and policy pages, membership links, assets, activities and other products retain their routes. The business inquiry form host `jinshuju.com` still uses ChinaMax; the official Weibo link on `weibo.com` still uses the existing Weibo policy. Sign-in, downloads, learning record sync, classes, subscriptions and native-app traffic were not tested.
