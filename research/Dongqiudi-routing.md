# 懂球帝：公开入口分流依据

基线：`a8398763bbaabf4490e59e826cc827804eacaaea`。新增 `DOMAIN,pc.dongqiudi.com`，对应 `⚽ 懂球帝` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [懂球帝 PC 站](https://pc.dongqiudi.com/)：匿名访问返回同主机 HTTP 200，可见懂球帝体育新闻、赛事及客户端二维码入口。HTML 引用 `sd.qunliao.info`、`bdimg7.qunliao.info` 和 `img1.qunliao.info` 的图片，页脚另有指向 `www.dongqiudi.com` 的客户端下载链接；未加载这些别域图片、扫描二维码或触发下载。
- [中国区 App Store](https://apps.apple.com/cn/app/id6740233629)：确认当前所列懂球帝 App 与发行方。商店未列开发者网站，所列隐私政策使用别域 `topic.dongdianqiu.com`，产品说明中的红单会员服务协议使用别域 `n.dongdianqiu.com`；未直接链接 PC 主机，也未实测会员流程。
- [懂球帝移动站的直播协议](https://m.dongqiudi.com/article/5306909.html)：这个别域页面标明懂球帝 Pro 的运营方，与 App Store 所列主体一致。用于互证服务身份，非直播功能测试。

官方链接与匿名观察只支持公开入口归属，不证明完整原生客户端流量；未登录、安装客户端或采集流量。

## 作用与边界

仅 PC 站主机的全部路径随组，包括该主机上的新闻、赛事和客户端介绍。移动站、另域图片、账号及 App Store 所列隐私政策与会员协议等主机不另纳入。未验证客户端下载安装、登录、直播播放、会员或原生 App 流量。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机页面或资源独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`www.dongqiudi.com`、`dongqiudi.com`、`m.dongqiudi.com`、`hao.dongqiudi.com`、`sd.qunliao.info`、`bdimg7.qunliao.info`、`img1.qunliao.info`、`topic.dongdianqiu.com`、`static1.dongdianqiu.com`、`n.dongdianqiu.com`、`www.hupu.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only the Dongqiudi desktop host `pc.dongqiudi.com` gets a DIRECT-first selector. All paths on that host follow the group, including its sports pages and client-introduction page elements. Other mobile, image, privacy and membership-agreement hosts, including `n.dongdianqiu.com`, retain their existing routes. The App Store does not link the desktop host directly; downloads, sign-in, live video, membership and native-app traffic were not tested.
