# 高途：公开入口分流依据

基线：`ea5204c55c3b437bde78cf895b297058324f25bb`。新增 `DOMAIN,www.gaotu.cn` → `📚 高途`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

- [中国区 App Store](https://apps.apple.com/cn/app/id1168617827)：高途，开发者广州高途科技有限公司，商店开发者网站为 `www.gaotu.cn`；[商店隐私入口](https://www.gaotu.cn/html/ad66a40b-f484-45d3-8be3-fffc5737e7e2) 匿名 GET HTTP 200，仅通用网站标题，未确认可读政策正文。[高途智学关联方 App 目录](https://static.gaotu.cn/protocols-new/Affiliated-App-Directory.html) GET HTTP 200 可读，明确广州高途科技有限公司负责高途 App，并列出同一隐私地址。
- 2026-12-23 匿名 GET [官网](https://www.gaotu.cn/) 与 [App 下载介绍页](https://www.gaotu.cn/download) 均 HTTP 200、无 Location，标题分别为高途与高途 App 官方下载介绍；[官方上课帮助](https://interactive.gaotu.cn/helpbook/ru-he-shang-ke.html) GET HTTP 200，明确高途 App 下载地址为 `www.gaotu.cn/download/`。HTTPS 裸域 `https://gaotu.cn/` HTTP 200、无 Location；HTTP 裸域 308 至 HTTPS www，仅记录首跳。
- 官网静态导航及资源标签声明 `m.gaotu.cn`、`gongkao.gaotu.cn`、`kaoyan.gaotu.cn`、`job.gaotu.cn`、`gsx.investorroom.com`、`i.gsxcdn.com`、`gtoss.gsxcdn.com`、`cstaticdun.126.net`、`g.alicdn.com`、`static.tongdun.net`；下载介绍页声明 `www.wenzaizhibo.com` 客户端下载链接。[公考下载介绍](https://gongkao.gaotu.cn/downloads) 和 [考研下载介绍](https://kaoyan.gaotu.cn/download) 匿名 GET HTTP 200，标题分别对应公考及考研；仅查看公开页面，不执行脚本、加载或下载资源。

- 2026-12-23 再次匿名 GET [高途官网](https://www.gaotu.cn/) HTTP 200、无 Location，实际静态 href 另声明 `www.gtgz.cn`、`suyang.gaotu.cn`、`baoyan.gaotu.cn`、`xinli.gaotu.cn`、`liuxue.gaotu.cn`；[高途智学关联方 App 目录](https://static.gaotu.cn/protocols-new/Affiliated-App-Directory.html) HTTP 200、无 Location，列出高中、素养、编程、乐学的另域隐私政策链接，分别为 `m.gtgz.cn`、`m.naiyouxuexi.com`、`m.gtqscz.com`、`m.gtlxai.com`。仅核对公开 href 与目录正文，未访问这些链接目标。

证据为公开官方关联及匿名观测，精确主机归属置信度高；不推断完整原生 App 流量或未观测的业务请求。

## 作用与边界

官网精确主机全部路径随组，包括集团多产品、下载介绍及可能存在的账号、课程和选课入口，非主 App 专属主机。HTTPS 裸域 `gaotu.cn` 本次返回自身主页、无跳转；HTTP 裸域返回 308，跳转落地 HTTPS www 后进入新组。另域帮助、关联方目录、移动站、公考、考研、招聘、投资者、CDN、验证码/风控及客户端下载安装资源独立匹配，`gsx.investorroom.com` 仍走 Final、`apps.apple.com` 仍走 Apple。仅查看公开页面及静态声明，未加载资源、执行脚本、登录、上课、报名、支付、下载或实测原生流量，不保证教育业务可用。 同主机集团产品介绍仍随组；另域集团产品入口及关联方另域隐私政策链接保持独立匹配，其中 `m.gtqscz.com`、`m.gtlxai.com` 仍走 Final。仅核对官方静态链接和目录，未进入链接目标或课程。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`；新增规则位于安全、游戏及已登记 App 之后、SiriAI 及通用规则之前；末尾 MATCH 不变。未实测 DNS、GeoIP 或 UDP。

排除对照：`gaotu.cn`、`interactive.gaotu.cn`、`static.gaotu.cn`、`m.gaotu.cn`、`gongkao.gaotu.cn`、`kaoyan.gaotu.cn`、`job.gaotu.cn`、`gsx.investorroom.com`、`i.gsxcdn.com`、`gtoss.gsxcdn.com`、`www.wenzaizhibo.com`、`cstaticdun.126.net`、`g.alicdn.com`、`static.tongdun.net`、`apps.apple.com`、`www.gtgz.cn`、`suyang.gaotu.cn`、`baoyan.gaotu.cn`、`xinli.gaotu.cn`、`liuxue.gaotu.cn`、`m.gtgz.cn`、`m.naiyouxuexi.com`、`m.gtqscz.com`、`m.gtlxai.com`。裸域来自公开根页和 HTTP 跳转观测；帮助及关联方目录来自上述官方页面；其余同品牌、投资者、资源和外部安装主机来自静态导航或标签，`apps.apple.com` 来自商店。基线 `gsx.investorroom.com` 保持 Final、`apps.apple.com` 保持 Apple，其他对照保持 ChinaMax。 新增九域分别来自集团官网实际 href 和关联方目录公开政策链接；`m.gtqscz.com`、`m.gtlxai.com` 基线保持 Final，其余七域保持 ChinaMax。 另外检查目标的子域、相似标签和伪装后缀。

## English scope

Only the official `www.gaotu.cn` entry host is covered, across all paths including group product pages, account/course and download entry pages; it is not exclusive to the main app. The HTTPS bare host returned its own homepage, while HTTP bare redirects to HTTPS www. Separate help, affiliated-app directory, mobile, exam, recruitment, investor, CDN, security and external installer hosts retain their routes; `gsx.investorroom.com` remains Final and `apps.apple.com` remains Apple. No assets or installers fetched, no scripts executed, no sign-in, lessons, enrollment, payments or native traffic tested.

On-host group product pages are covered; off-host group product links and affiliated-app privacy-policy links retain their existing routes. `m.gtqscz.com` and `m.gtlxai.com` remain Final. Only public links and the directory were inspected, not their destinations or courses.
