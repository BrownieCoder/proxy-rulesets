# 豆包：公开入口分流依据

基线：`85899a4adcf21d02f289a00bd40f033c691cdd4d`。新增 `DOMAIN,www.doubao.com`，对应 `🤖 豆包` 策略组，默认直连（DIRECT），也可手动选择节点或 Final。

## 官方依据

- [豆包网页版](https://www.doubao.com/)：本轮匿名访问跳转到同主机 `/chat/`，可见官方页面标题，未验证登录或对话功能。
- [豆包桌面版下载介绍](https://www.doubao.com/download/desktop)：同主机匿名获取页面标题指向桌面版下载介绍；未访问安装包或验证下载链路。
- 匿名检查[聊天页](https://www.doubao.com/chat/)和上述下载介绍页的 HTML，确认两页分别有脚本与样式表引用指向另域 `lf-flow-web-cdn.doubao.com`。未执行脚本、下载资源或验证页面渲染。
- [中国区 App Store](https://apps.apple.com/cn/app/id6459478672)：确认豆包客户端发行方，页面所列开发者隐私链接使用 `www.doubao.com`。
- [豆包官方付费服务协议](https://www.doubao.com/legal/ey01)：公开协议明确列出网页版官方地址 `www.doubao.com/chat/`，与各类客户端及 API 分开说明；协议本身同主机。
- [字节跳动产品目录](https://www.bytedance.com/products-services)：将豆包列为中国市场产品；集团站不纳入。

证据支持公开主机的归属，不证明原生客户端的请求范围。未登录、安装客户端或采集流量。

## 作用与边界

同主机所有路径（含聊天页面、桌面版下载介绍和 App Store 所列隐私政策）随组。裸域、另域反馈邮箱、字节跳动及火山引擎其他服务、其他素材、认证和接口主机不另纳入。未登录、发送消息、上传文件、测试安装或付款；不代表覆盖整个原生 App。 规则按主机匹配，不按 URL 路径或进程匹配；跨主机跳转独立匹配，可能使用不同出口。

基线离线域名模型的原首匹配为 `ChinaMax → 🇨🇳 China-Global`。新增项位于安全、游戏和既有 App 规则之后、SiriAI 与通用规则之前，末尾 MATCH 不变。未实测 DNS、GeoIP、UDP 或原生 App 行为。

对照：`doubao.com`、`mail.doubao.com`、`lf-flow-web-cdn.doubao.com`、`www.bytedance.com`、`seed.bytedance.com`、`www.volcengine.com`、`www.douyin.com`、`yuanbao.tencent.com`、`chat.deepseek.com` 保持相对基线的路由；另核对目标的子域、相似标签及伪装后缀。

## English scope

Only `www.doubao.com` gets a dedicated DIRECT-first selector. All paths on that hostname, including the chat page, desktop-download introduction and linked privacy policy, follow it. Other ByteDance services and hosts, including the static asset host `lf-flow-web-cdn.doubao.com`, are excluded. Native-app behavior, sign-in, chat, uploads, installations and payments were not tested.
