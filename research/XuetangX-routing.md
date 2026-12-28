# 学堂在线：公开入口分流依据

基线：`1e41b903b1f16bc061ef07dc7f601c34796b6404`。新增 `DOMAIN,www.xuetangx.com` → `🏫 学堂在线`。默认直连（DIRECT），可手动选择节点或 Final。

## 官方依据

核验日期：2026-12-28。仅检查公开材料；官网归属依据不等于原生客户端流量观测。

- [中国区 App Store](https://apps.apple.com/cn/app/id911639256)：学堂在线。商店开发者网站指向 [学堂在线 App 下载介绍](https://www.xuetangx.com/app/download)，隐私入口为 [另域协议](https://next.xuetangx.com/app/protocol)。这两页与 [官网根页](https://www.xuetangx.com/) 匿名 GET 均为 HTTP 200、无 Location，均返回标题为学堂在线精品在线课程学习平台的静态框架，未执行脚本，不声称看到可操作的下载界面或政策正文。`https://xuetangx.com/` 首跳 HTTP 302 至 www 根页。
- 官网及下载介绍页的 link/script 标签列出 `proxt-cdn.xuetangx.com`、`qn-c27.xuetangx.com`、`s.xuetangx.com`、`static-cdn.xuetangx.com`、`storagecdn.xuetangx.com`、`fe-static-yuketang.yuketang.cn`、`cdn.mathjax.org` 和 `res.wx.qq.com`。`xuetangx.com` 来自首跳，`next.xuetangx.com` 来自商店隐私链接。以上均仅核对公开页面与静态声明，不请求链接目标或加载附加资源；`apps.apple.com` 为商店隔离对照。

证据对精确主机与产品的公开关联提供较高置信度，不据此认定所有 App 请求都使用该主机。

## 作用与边界

`www.xuetangx.com` 全部路径随组，包括同主机 App 下载介绍及可能存在的账号、课程、考试入口。裸域首跳保留，落地 www 才入组。另域协议、雨课堂、共享资源与微信脚本主机保持原路由，`cdn.mathjax.org` 仍走 Final。仅核对静态框架，未登录、选课、考试、执行脚本、下载或实测原生流量。 只匹配 www 官网的精确主机。学分课指南与两个学校专属入口分别选路，实际课程入口以所在学校通知为准。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机请求独立匹配，可能使用不同出口。

基线离线首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增规则位于隐私与劫持拦截、游戏和既有 App 之后，SiriAI 及通用规则之前；保留原有游戏回退和末尾 MATCH。只做离线域名首匹配验证，不包含真实 DNS、GeoIP、UDP 或设备端抓包。

### 另域入口与静态证据

2026-12-28 · [学堂云指南一，第 3 页](https://qn-next.xuetangx.com/17114448942104.pdf#page=3)、[学堂云指南二，第 2 页](https://qn-next.xuetangx.com/16883613741834.pdf#page=2)。公开指南由 qn-next.xuetangx.com 托管。第一份第 3 页和第二份第 2 页分别明确 hzau.yuketang.cn、sycm.yuketang.cn 为学校专属学习入口；第二份还区分学校平台与公共官网。仅核对指定页面，不访问校内入口、登录、选课或考试。

新增排除对照（3 项）：下列结果以本 PR 原始提交与共同基线分别核对，两者一致，并非将这些主机加入分流。

- `ChinaMax → 🇨🇳 China-Global`：`qn-next.xuetangx.com`、`hzau.yuketang.cn`、`sycm.yuketang.cn`。

以下为本 PR 单独对比该基线的排除结果；其他独立规则后续可能改变它们的首匹配。本组不接管这些主机。

- `ChinaMax → 🇨🇳 China-Global`：`xuetangx.com`、`next.xuetangx.com`、`proxt-cdn.xuetangx.com`、`qn-c27.xuetangx.com`、`s.xuetangx.com`、`static-cdn.xuetangx.com`、`storagecdn.xuetangx.com`、`fe-static-yuketang.yuketang.cn`、`res.wx.qq.com`。
- `MATCH → 🧭 Final`：`cdn.mathjax.org`。
- `Apple → 🍎 Apple`：`apps.apple.com`。

另外检查目标的子域、相似标签及伪装后缀，均不纳入。

## English scope

All paths on `www.xuetangx.com` are covered, including the App download entry and possible account, course and exam pages. The bare host retains its first-hop route before redirecting to www. Separate policy, Rain Classroom, shared resources and WeChat script hosts remain independent; `cdn.mathjax.org` stays on Final. Static shells only; no sign-in, enrollment, exams, scripts, downloads or native traffic tested. The www site is an exact match only. The guide host and the two documented school-specific platforms keep their separate routes; use the entry specified by the relevant school. Only public guide pages were inspected, not sign-in, classes or exams. Matching is by exact host, not by URL path or process. Cross-host requests are routed independently. The default is DIRECT; neither native App coverage nor service availability is guaranteed.
