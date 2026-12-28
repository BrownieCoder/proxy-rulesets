# Proxy Rulesets

常用 AI、Apple、游戏和网络服务的公开分流规则。

**选服务 → 查看说明 → 复制规则地址。全部在这个 GitHub 仓库里完成。**

[服务目录](#服务目录) · [怎么获取](#怎么获取) · [常见问题](#常见问题) · [English](README.en.md)

## 服务目录

点击服务名称查看作用和影响范围；点击「获取地址」进入可复制的地址代码块，点击「查看规则」直接阅读文件。

<!-- SERVICE-CATALOG:START -->
[AI](#ai) · [游戏](#游戏) · [Apple 与网络](#apple-与网络) · [影音](#影音) · [购物](#购物) · [出行](#出行) · [社交](#社交) · [生活服务](#生活服务) · [支付与其他](#支付与其他) · [办公](#办公) · [工具](#工具) · [教育](#教育) · [安全与基础](#安全与基础)

### AI

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [Siri AI / Apple Intelligence](services/siri-ai.md) | Siri、听写、云端计算与 AI 扩展的 5 个精确主机。 | [获取地址](services/siri-ai.md#规则地址) · [查看规则](ruleset/SiriAI.yaml) |
| [ChatGPT / OpenAI](services/openai.md) | ChatGPT、OpenAI 与相关连接服务。 | [获取地址](services/openai.md#规则地址) · [查看规则](ruleset/OpenAI_No_Resolve.yaml) |
| [Claude](services/claude.md) | Claude 的上游基础规则。 | [获取地址](services/claude.md#规则地址) · [查看规则](ruleset/Claude_No_Resolve.yaml) |
| [Gemini](services/gemini.md) | Gemini 与相关 Google AI 服务。 | [获取地址](services/gemini.md#规则地址) · [查看规则](ruleset/Gemini_No_Resolve.yaml) |
| [腾讯元宝 / Tencent Yuanbao](services/tencent-yuanbao.md) | 仅 yuanbao.tencent.com：元宝网页版和下载中心导航，不代表完整 App 流量。 | [获取地址](services/tencent-yuanbao.md#规则地址) · [查看规则](ruleset/TencentYuanbao.yaml) |
| [豆包 / Doubao](services/doubao.md) | 仅 www.doubao.com：豆包网页版、桌面版下载介绍和同主机协议，不代表完整 App 流量。 | [获取地址](services/doubao.md#规则地址) · [查看规则](ruleset/Doubao.yaml) |

### 游戏

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [国际游戏](services/international-gaming.md) | 保护已确认的国际服、发行与游戏 SDK。 | [获取地址](services/international-gaming.md#规则地址) · [查看规则](ruleset/InternationalGaming.yaml) |
| [中国游戏](services/china-gaming.md) | 已确认的国服官网、登录、更新和下载服务。 | [获取地址](services/china-gaming.md#规则地址) · [查看规则](ruleset/ChinaGaming.yaml) |
| [Steam](services/steam.md) | Steam 商店、社区与相关全球服务。 | [获取地址](services/steam.md#规则地址) · [查看规则](ruleset/Steam_No_Resolve.yaml) |
| [Steam 下载与蒸汽平台](services/steam-cn.md) | 上游 SteamCN 下载相关规则。 | [获取地址](services/steam-cn.md#规则地址) · [查看规则](ruleset/SteamCN_No_Resolve.yaml) |

### Apple 与网络

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [Apple 服务](services/apple.md) | Apple 通用网络服务。 | [获取地址](services/apple.md#规则地址) · [查看规则](ruleset/Apple_No_Resolve.yaml) |
| [Google](services/google.md) | Google 通用网络服务。 | [获取地址](services/google.md#规则地址) · [查看规则](ruleset/Google_No_Resolve.yaml) |
| [Microsoft](services/microsoft.md) | Microsoft 通用网络服务。 | [获取地址](services/microsoft.md#规则地址) · [查看规则](ruleset/Microsoft_No_Resolve.yaml) |

### 影音

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [YouTube](services/youtube.md) | YouTube 视频及相关资源。 | [获取地址](services/youtube.md#规则地址) · [查看规则](ruleset/YouTube_No_Resolve.yaml) |
| [爱奇艺 / iQIYI](services/iqiyi.md) | 仅官网和客户端介绍页共用的 www.iqiyi.com 精确公开入口。 | [获取地址](services/iqiyi.md#规则地址) · [查看规则](ruleset/IQIYI.yaml) |
| [快手 / Kuaishou](services/kuaishou.md) | 快手品牌官网和移动跳转入口，共 2 个精确主机，仅控制部分公开入口。 | [获取地址](services/kuaishou.md#规则地址) · [查看规则](ruleset/Kuaishou.yaml) |
| [腾讯视频 / Tencent Video](services/tencent-video.md) | 桌面、移动和公开会员入口的 4 个精确主机，不代表完整播放链路。 | [获取地址](services/tencent-video.md#规则地址) · [查看规则](ruleset/TencentVideo.yaml) |
| [QQ 音乐](services/qq-music.md) | QQ 音乐官网、同主机资源及声明的下载入口，共 3 个精确主机。 | [获取地址](services/qq-music.md#规则地址) · [查看规则](ruleset/QQMusic.yaml) |
| [网易云音乐](services/netease-music.md) | 官网及部分静态、图片资源的 8 个精确主机。 | [获取地址](services/netease-music.md#规则地址) · [查看规则](ruleset/NetEaseMusic.yaml) |
| [哔哩哔哩](services/bilibili.md) | 哔哩哔哩服务。 | [获取地址](services/bilibili.md#规则地址) · [查看规则](ruleset/Bilibili_No_Resolve.yaml) |
| [抖音](services/douyin.md) | 抖音官网与公开页面实际使用的静态资源，共 3 个精确主机。 | [获取地址](services/douyin.md#规则地址) · [查看规则](ruleset/Douyin.yaml) |
| [TikTok](services/tiktok.md) | TikTok 内容及相关网络服务。 | [获取地址](services/tiktok.md#规则地址) · [查看规则](ruleset/TikTok_No_Resolve.yaml) |
| [Disney+](services/disney.md) | Disney+ 及相关媒体资源。 | [获取地址](services/disney.md#规则地址) · [查看规则](ruleset/Disney_No_Resolve.yaml) |
| [Netflix](services/netflix.md) | Netflix 内容及相关资源。 | [获取地址](services/netflix.md#规则地址) · [查看规则](ruleset/Netflix_No_Resolve.yaml) |
| [其他国际媒体](services/global-media.md) | 现有上游国际媒体集合。 | [获取地址](services/global-media.md#规则地址) · [查看规则](ruleset/GlobalMedia_Classical_No_Resolve.yaml) |
| [优酷 / Youku](services/youku.md) | 优酷官网一个已核实精确主机；不包含共享资源或完整播放链路。 | [获取地址](services/youku.md#规则地址) · [查看规则](ruleset/Youku.yaml) |
| [芒果TV / Mango TV](services/mango-tv.md) | 仅 www.mgtv.com 一个精确公开入口，包含同主机客户端介绍页。 | [获取地址](services/mango-tv.md#规则地址) · [查看规则](ruleset/MangoTV.yaml) |
| [猫眼 / Maoyan](services/maoyan.md) | 仅 www.maoyan.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/maoyan.md#规则地址) · [查看规则](ruleset/Maoyan.yaml) |
| [斗鱼 / DouYu](services/douyu.md) | 仅 m.douyu.com 的移动直播网页及打开 App 入口，不代表完整 App 流量。 | [获取地址](services/douyu.md#规则地址) · [查看规则](ruleset/DouYu.yaml) |
| [喜马拉雅 / Ximalaya](services/ximalaya.md) | 仅 m.ximalaya.com 的移动网页、电台目录及 App 分享入口，不代表完整 App 流量。 | [获取地址](services/ximalaya.md#规则地址) · [查看规则](ruleset/Ximalaya.yaml) |
| [虎牙直播 / Huya Live](services/huya-live.md) | 仅 hd.huya.com 的公开网页，含下载介绍、活动和开放平台文档，不代表完整 App 流量。 | [获取地址](services/huya-live.md#规则地址) · [查看规则](ruleset/HuyaLive.yaml) |
| [西瓜视频 / Xigua Video](services/xigua-video.md) | 仅 m.ixigua.com 的公开移动网页与同主机 App 下载介绍，不代表完整 App 流量。 | [获取地址](services/xigua-video.md#规则地址) · [查看规则](ruleset/XiguaVideo.yaml) |
| [小宇宙 / Xiaoyuzhou](services/xiaoyuzhou.md) | 仅 www.xiaoyuzhoufm.com 的小宇宙官网、节目与单集网页，不代表完整 App 流量。 | [获取地址](services/xiaoyuzhou.md#规则地址) · [查看规则](ruleset/XiaoYuZhou.yaml) |
| [好看视频 / Haokan Video](services/haokan-video.md) | 仅 haokan.baidu.com：好看视频公开网页、下载介绍与条款，不代表完整 App 流量。 | [获取地址](services/haokan-video.md#规则地址) · [查看规则](ruleset/HaokanVideo.yaml) |
| [央视频 / Yangshipin](services/yangshipin.md) | 仅 www.yangshipin.cn：央视频官网、节目入口与 App 下载展示，不代表完整 App 流量。 | [获取地址](services/yangshipin.md#规则地址) · [查看规则](ruleset/Yangshipin.yaml) |
| [快看漫画 / Kuaikan Comics](services/kuaikan.md) | 仅 www.kuaikanmanhua.com：快看漫画官网、公开漫画栏目和同主机用户协议，不代表完整 App 流量。 | [获取地址](services/kuaikan.md#规则地址) · [查看规则](ruleset/Kuaikan.yaml) |
| [AcFun 弹幕视频网 / AcFun](services/acfun.md) | 仅 www.acfun.cn：AcFun 官网及同主机的帮助与政策入口，不代表完整 App 流量。 | [获取地址](services/acfun.md#规则地址) · [查看规则](ruleset/AcFun.yaml) |
| [起点读书 / Qidian Reading](services/qidian-reading.md) | 仅 www.qidian.com：起点中文网官网公开入口，不代表完整 App 流量。 | [获取地址](services/qidian-reading.md#规则地址) · [查看规则](ruleset/QidianReading.yaml) |
| [荔枝 / Lizhi FM](services/lizhi-fm.md) | 仅 www.lizhi.fm：荔枝官网及同主机的公开节目与平台页面；不代表完整 App 流量。 | [获取地址](services/lizhi-fm.md#规则地址) · [查看规则](ruleset/LizhiFM.yaml) |
| [酷狗音乐 / KuGou Music](services/kugou-music.md) | 仅 www.kugou.com：酷狗音乐官网和同主机的公开入口；不代表完整 App 流量。 | [获取地址](services/kugou-music.md#规则地址) · [查看规则](ruleset/KugouMusic.yaml) |
| [酷我音乐 / Kuwo Music](services/kuwo-music.md) | 仅 www.kuwo.cn：酷我音乐官网及同主机的公开产品页面，不代表完整 App 流量。 | [获取地址](services/kuwo-music.md#规则地址) · [查看规则](ruleset/KuwoMusic.yaml) |
| [咪咕音乐 / Migu Music](services/migu-music.md) | 仅 music.migu.cn：咪咕音乐公开网站与同主机的入口页面，不代表完整 App 流量。 | [获取地址](services/migu-music.md#规则地址) · [查看规则](ruleset/MiguMusic.yaml) |
| [全民K歌 / WeSing](services/wesing.md) | 仅 kg.qq.com：全民K歌产品官网与同主机公开协议入口，不代表完整 App 流量。 | [获取地址](services/wesing.md#规则地址) · [查看规则](ruleset/WeSing.yaml) |
| [咪咕视频 / Migu Video](services/migu-video.md) | 仅 www.miguvideo.com：咪咕视频官网和同主机的体育、节目入口，不代表完整 App 流量。 | [获取地址](services/migu-video.md#规则地址) · [查看规则](ruleset/MiguVideo.yaml) |
| [腾讯动漫 / Tencent Comics](services/tencent-comics.md) | 仅 ac.qq.com：腾讯动漫官网及同主机公开内容入口，不代表完整 App 流量。 | [获取地址](services/tencent-comics.md#规则地址) · [查看规则](ruleset/TencentComics.yaml) |
| [QQ阅读 / QQ Reading](services/qq-reading.md) | 仅 book.qq.com：QQ阅读公开门户及同主机内容页面，不代表完整 App 流量。 | [获取地址](services/qq-reading.md#规则地址) · [查看规则](ruleset/QQReading.yaml) |
| [蜻蜓FM / Qingting FM](services/qingting-fm.md) | 仅 www.qtfm.cn：蜻蜓FM官网公开门户和同主机入口，不代表完整 App 流量。 | [获取地址](services/qingting-fm.md#规则地址) · [查看规则](ruleset/QingtingFM.yaml) |
| [猫耳FM / Maoer FM](services/maoer-fm.md) | 仅 www.missevan.com：猫耳FM官网和同主机公开节目入口，不代表完整 App 流量。 | [获取地址](services/maoer-fm.md#规则地址) · [查看规则](ruleset/MaoerFM.yaml) |
| [汽水音乐 / Qishui Music](services/qishui-music.md) | 仅 qishui.douyin.com：汽水音乐品牌公开入口及同主机页面，不代表完整 App 流量。 | [获取地址](services/qishui-music.md#规则地址) · [查看规则](ruleset/QishuiMusic.yaml) |

### 购物

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [京东 / JD](services/jd.md) | 京东移动商城、App 入口和图片静态资源的 8 个精确主机。 | [获取地址](services/jd.md#规则地址) · [查看规则](ruleset/JD.yaml) |
| [淘宝 / Taobao](services/taobao.md) | 淘宝官网、移动跳转、客户端下载与商品网页入口的 4 个精确主机。 | [获取地址](services/taobao.md#规则地址) · [查看规则](ruleset/Taobao.yaml) |
| [闲鱼 / Xianyu](services/xianyu.md) | 闲鱼官网、根域跳转及公开条款入口的 3 个精确主机。 | [获取地址](services/xianyu.md#规则地址) · [查看规则](ruleset/Xianyu.yaml) |
| [拼多多 / Pinduoduo](services/pinduoduo.md) | 拼多多公开官网、移动商城入口及图片资源的 5 个精确主机。 | [获取地址](services/pinduoduo.md#规则地址) · [查看规则](ruleset/Pinduoduo.yaml) |
| [得物 / Dewu](services/dewu.md) | 仅 dewu.com 与 www.dewu.com 两个精确公开官网入口。 | [获取地址](services/dewu.md#规则地址) · [查看规则](ruleset/Dewu.yaml) |
| [盒马 / Freshippo](services/freshippo.md) | 仅 www.freshhema.com、www.freshippo.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/freshippo.md#规则地址) · [查看规则](ruleset/Freshippo.yaml) |
| [叮咚买菜 / Dingdong Maicai](services/dingdong-maicai.md) | 仅 www.100.me 的官网及同主机 App 下载入口，不代表完整 App 流量。 | [获取地址](services/dingdong-maicai.md#规则地址) · [查看规则](ruleset/DingdongMaicai.yaml) |
| [唯品会 / Vipshop](services/vipshop.md) | 仅 www.vip.com 的中国消费者公开主站，不代表完整 App 流量。 | [获取地址](services/vipshop.md#规则地址) · [查看规则](ruleset/Vipshop.yaml) |
| [朴朴超市 / Pupu Mall](services/pupu-mall.md) | 仅 www.pupumall.com：朴朴超市公开官网、业务介绍及 App 下载展示，不代表完整 App 流量。 | [获取地址](services/pupu-mall.md#规则地址) · [查看规则](ruleset/PupuMall.yaml) |
| [什么值得买 / SMZDM](services/smzdm.md) | 仅 www.smzdm.com：消费指南、好价和产品内容的官网入口，不代表完整 App 流量。 | [获取地址](services/smzdm.md#规则地址) · [查看规则](ruleset/SMZDM.yaml) |
| [转转 / Zhuanzhuan](services/zhuanzhuan.md) | 仅 www.zhuanzhuan.com：转转品牌官网和同主机的公开服务介绍，不代表完整 App 流量。 | [获取地址](services/zhuanzhuan.md#规则地址) · [查看规则](ruleset/Zhuanzhuan.yaml) |
| [苏宁易购 / Suning](services/suning.md) | 仅 www.suning.com：苏宁易购官网与同主机的公开商城入口，不代表完整 App 流量。 | [获取地址](services/suning.md#规则地址) · [查看规则](ruleset/Suning.yaml) |
| [1688 / Alibaba 1688](services/1688.md) | 仅 www.1688.com：1688 买家市场的官网主机及同机公开入口，不代表完整 App 流量。 | [获取地址](services/1688.md#规则地址) · [查看规则](ruleset/Alibaba1688.yaml) |
| [网易严选 / NetEase Yanxuan](services/netease-yanxuan.md) | 仅 you.163.com：网易严选官方网页版及同主机公开商城入口，不代表完整 App 流量。 | [获取地址](services/netease-yanxuan.md#规则地址) · [查看规则](ruleset/NetEaseYanxuan.yaml) |

### 出行

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [铁路12306 / Railway 12306](services/railway-12306.md) | 官方门户、客户端介绍与声明的 Android 下载入口，共 3 个精确主机。 | [获取地址](services/railway-12306.md#规则地址) · [查看规则](ruleset/Railway12306.yaml) |
| [携程旅行 / Ctrip](services/ctrip.md) | 携程官网、移动、App 推广及机酒火车度假网页的 7 个精确入口主机。 | [获取地址](services/ctrip.md#规则地址) · [查看规则](ruleset/Ctrip.yaml) |
| [百度地图 / Baidu Map](services/baidu-map.md) | 百度地图官网、JSAPI 入口与网页资源的 4 个精确主机。 | [获取地址](services/baidu-map.md#规则地址) · [查看规则](ruleset/BaiduMap.yaml) |
| [高德地图 / AMap](services/amap.md) | 高德官网、移动入口与公开地图接口的六个精确主机。 | [获取地址](services/amap.md#规则地址) · [查看规则](ruleset/Amap.yaml) |
| [滴滴出行 / DiDi](services/didi.md) | 仅 www.didichuxing.com 与 www.didiglobal.com 两个精确公开官网入口。 | [获取地址](services/didi.md#规则地址) · [查看规则](ruleset/Didi.yaml) |
| [腾讯地图 / Tencent Map](services/tencent-map.md) | 仅 map.qq.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/tencent-map.md#规则地址) · [查看规则](ruleset/TencentMap.yaml) |
| [飞猪 / Fliggy](services/fliggy.md) | 仅 www.fliggy.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/fliggy.md#规则地址) · [查看规则](ruleset/Fliggy.yaml) |
| [同程旅行 / Tongcheng Travel](services/tongcheng-travel.md) | 仅 m.ly.com 的移动旅行网页及 App 导流入口，不代表完整 App 流量。 | [获取地址](services/tongcheng-travel.md#规则地址) · [查看规则](ruleset/TongchengTravel.yaml) |
| [去哪儿旅行 / Qunar](services/qunar.md) | 仅 www.qunar.com：去哪儿公开门户和同主机平台说明，不代表完整 App 流量。 | [获取地址](services/qunar.md#规则地址) · [查看规则](ruleset/Qunar.yaml) |
| [航旅纵横 / Umetrip](services/umetrip.md) | 仅 www.umetrip.com：航旅纵横 App Store 所列隐私声明及同主机导航入口，不代表完整 App 流量。 | [获取地址](services/umetrip.md#规则地址) · [查看规则](ruleset/Umetrip.yaml) |
| [T3 出行 / T3 Go](services/t3-go.md) | 仅 www.t3go.cn：T3 出行官网与同主机乘客、企业和司机介绍，不代表完整 App 流量。 | [获取地址](services/t3-go.md#规则地址) · [查看规则](ruleset/T3Go.yaml) |
| [哈啰 / HelloBike](services/hellobike.md) | 仅 hellobike.com：哈啰官网及同主机的 App 和集团业务介绍，不代表完整 App 流量。 | [获取地址](services/hellobike.md#规则地址) · [查看规则](ruleset/HelloBike.yaml) |
| [嘀嗒出行 / Dida Chuxing](services/dida-chuxing.md) | 仅 www.didachuxing.com：嘀嗒出行官网和同主机的公开介绍，不代表完整 App 流量。 | [获取地址](services/dida-chuxing.md#规则地址) · [查看规则](ruleset/DidaChuxing.yaml) |
| [曹操出行 / CaoCao Mobility](services/caocao-chuxing.md) | 仅 www.caocao.com.cn：曹操出行官网及同主机产品、公司业务介绍，不代表完整 App 流量。 | [获取地址](services/caocao-chuxing.md#规则地址) · [查看规则](ruleset/CaocaoChuxing.yaml) |
| [马蜂窝 / Mafengwo](services/mafengwo.md) | 仅 www.mafengwo.cn：马蜂窝官网主机及同机公开入口，不代表完整 App 流量。 | [获取地址](services/mafengwo.md#规则地址) · [查看规则](ruleset/Mafengwo.yaml) |
| [途牛旅游 / Tuniu](services/tuniu.md) | 仅 www.tuniu.com：途牛旅游官网主机和同主机公开路径，不代表完整 App 流量。 | [获取地址](services/tuniu.md#规则地址) · [查看规则](ruleset/Tuniu.yaml) |
| [中国东方航空 / China Eastern Airlines](services/china-eastern.md) | 仅 www.ceair.com：中国东方航空官方商店开发者网站及同主机公开入口，不代表完整 App 流量。 | [获取地址](services/china-eastern.md#规则地址) · [查看规则](ruleset/ChinaEastern.yaml) |
| [中国南方航空 / China Southern Airlines](services/china-southern.md) | 仅 www.csair.com：中国南方航空官方网页版及同主机公开入口，不代表完整 App 流量。 | [获取地址](services/china-southern.md#规则地址) · [查看规则](ruleset/ChinaSouthern.yaml) |
| [首旅如家 / BTG Homeinns](services/bth-hotels.md) | 仅 www.bthhotels.com：集团酒店官网及同主机 App 下载介绍和多品牌酒店入口，不代表完整 App 流量。 | [获取地址](services/bth-hotels.md#规则地址) · [查看规则](ruleset/BTHHotels.yaml) |
| [海南航空 / Hainan Airlines](services/hainan-airlines.md) | 仅 www.hnair.com：海航官网及同主机航班和客户端介绍，不代表完整 App 流量。 | [获取地址](services/hainan-airlines.md#规则地址) · [查看规则](ruleset/HainanAirlines.yaml) |
| [春秋航空 / Spring Airlines](services/spring-airlines.md) | 仅 www.ch.com：春秋航空官网、同主机机票入口及公开政策，不代表完整 App 流量。 | [获取地址](services/spring-airlines.md#规则地址) · [查看规则](ruleset/SpringAirlines.yaml) |
| [小鹏汽车 / XPENG](services/xpeng.md) | 仅 www.xiaopeng.com：小鹏官网、同主机车型与 App 介绍，不代表完整 App 流量。 | [获取地址](services/xpeng.md#规则地址) · [查看规则](ruleset/XPeng.yaml) |
| [理想汽车 / Li Auto](services/li-auto.md) | 仅 www.lixiang.com：理想汽车官网、同主机车型与 App 介绍，不代表完整 App 流量。 | [获取地址](services/li-auto.md#规则地址) · [查看规则](ruleset/LiAuto.yaml) |
| [吉利汽车 / Geely Auto](services/geely-auto.md) | 仅 www.geely.com：吉利汽车官网及同主机车型、App 下载介绍，不代表完整 App 流量。 | [获取地址](services/geely-auto.md#规则地址) · [查看规则](ruleset/GeelyAuto.yaml) |
| [四川航空 / Sichuan Airlines](services/sichuan-airlines.md) | 仅 www.sichuanair.com：四川航空官网、同主机机票及手机客户端介绍，不代表完整 App 流量。 | [获取地址](services/sichuan-airlines.md#规则地址) · [查看规则](ruleset/SichuanAirlines.yaml) |

### 社交

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [知乎](services/zhihu.md) | 知乎网页、公开前端 API 配置及图片静态资源的 8 个精确主机。 | [获取地址](services/zhihu.md#规则地址) · [查看规则](ruleset/Zhihu.yaml) |
| [小红书 / RedNote](services/xiaohongshu.md) | 小红书、RedNote 与专用图片、视频资源的四个第一方根域。 | [获取地址](services/xiaohongshu.md#规则地址) · [查看规则](ruleset/Xiaohongshu.yaml) |
| [豆瓣](services/douban.md) | 豆瓣公开网页、登录入口与图像和静态资源的 8 个精确主机。 | [获取地址](services/douban.md#规则地址) · [查看规则](ruleset/Douban.yaml) |
| [Telegram](services/telegram.md) | Telegram 网络连接与资源。 | [获取地址](services/telegram.md#规则地址) · [查看规则](ruleset/Telegram_No_Resolve.yaml) |
| [X / Twitter](services/twitter.md) | X / Twitter 服务及媒体资源。 | [获取地址](services/twitter.md#规则地址) · [查看规则](ruleset/Twitter_No_Resolve.yaml) |
| [Discord](services/discord.md) | Discord 语音、聊天及相关资源。 | [获取地址](services/discord.md#规则地址) · [查看规则](ruleset/Discord_No_Resolve.yaml) |
| [微信 / WeChat](services/wechat.md) | 仅 weixin.qq.com 一个已核实的官方公开入口。 | [获取地址](services/wechat.md#规则地址) · [查看规则](ruleset/WeChat.yaml) |
| [微博 / Weibo](services/weibo.md) | 仅 weibo.com 与 www.weibo.com 两个精确公开入口主机。 | [获取地址](services/weibo.md#规则地址) · [查看规则](ruleset/Weibo.yaml) |
| [腾讯 QQ / Tencent QQ](services/tencent-qq.md) | 仅 im.qq.com 一个精确公开入口主机，不是完整 QQ 客户端分流。 | [获取地址](services/tencent-qq.md#规则地址) · [查看规则](ruleset/TencentQQ.yaml) |
| [虎扑 / Hupu](services/hupu.md) | 仅 www.hupu.com：虎扑公开门户和同主机协议，不代表完整 App 流量。 | [获取地址](services/hupu.md#规则地址) · [查看规则](ruleset/Hupu.yaml) |
| [百度贴吧 / Baidu Tieba](services/baidu-tieba.md) | 仅 tieba.baidu.com：百度贴吧的开发者网站和同主机客户端协议入口，不代表完整 App 流量。 | [获取地址](services/baidu-tieba.md#规则地址) · [查看规则](ruleset/BaiduTieba.yaml) |
| [网易 LOFTER / NetEase LOFTER](services/lofter.md) | 仅 www.lofter.com：网易 LOFTER 官网、同主机登录入口和公开政策，不代表完整 App 流量。 | [获取地址](services/lofter.md#规则地址) · [查看规则](ruleset/LOFTER.yaml) |
| [脉脉 / Maimai](services/maimai.md) | 仅 maimai.cn：脉脉官网及其同主机公开入口，不代表完整 App 流量。 | [获取地址](services/maimai.md#规则地址) · [查看规则](ruleset/Maimai.yaml) |
| [Soul / Soul App](services/soul.md) | 仅 www.soulapp.cn：Soul 官网及其同主机公开介绍，不代表完整 App 流量。 | [获取地址](services/soul.md#规则地址) · [查看规则](ruleset/Soul.yaml) |
| [今日头条 / Toutiao](services/toutiao.md) | 仅 www.toutiao.com：今日头条公开网站及同主机协议入口，不代表完整 App 流量。 | [获取地址](services/toutiao.md#规则地址) · [查看规则](ruleset/Toutiao.yaml) |
| [知识星球 / Zhishi Xingqiu](services/zhishixingqiu.md) | 仅 www.zsxq.com：知识星球产品官网和同主机公开介绍，不代表完整 App 流量。 | [获取地址](services/zhishixingqiu.md#规则地址) · [查看规则](ruleset/ZhishiXingqiu.yaml) |
| [美篇 / Meipian](services/meipian.md) | 仅 www.meipian.cn：美篇官网及同主机公开内容、协议入口，不代表完整 App 流量。 | [获取地址](services/meipian.md#规则地址) · [查看规则](ruleset/Meipian.yaml) |
| [即刻 / Jike](services/jike.md) | 仅 www.okjike.com：即刻官方 App 介绍及同主机公开入口，不代表完整 App 流量。 | [获取地址](services/jike.md#规则地址) · [查看规则](ruleset/Jike.yaml) |

### 生活服务

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [美团](services/meituan.md) | 官网、消费和外卖入口与部分资源的 7 个精确主机。 | [获取地址](services/meituan.md#规则地址) · [查看规则](ruleset/Meituan.yaml) |
| [BOSS 直聘 / BOSS Zhipin](services/boss-zhipin.md) | BOSS 直聘官网与官网链接的 App 入口页，共两个精确公开主机。 | [获取地址](services/boss-zhipin.md#规则地址) · [查看规则](ruleset/BossZhipin.yaml) |
| [顺丰速运 / SF Express](services/sf-express.md) | 仅 www.sf-express.com 一个公开官网入口，不是完整寄查件 App 分流。 | [获取地址](services/sf-express.md#规则地址) · [查看规则](ruleset/SFExpress.yaml) |
| [货拉拉 / Huolala](services/huolala.md) | 仅 www.huolala.cn 的精确公开入口，不是完整 App 分流。 | [获取地址](services/huolala.md#规则地址) · [查看规则](ruleset/Huolala.yaml) |
| [微信读书 / WeRead](services/wechat-reading.md) | 仅 weread.qq.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/wechat-reading.md#规则地址) · [查看规则](ruleset/WeChatReading.yaml) |
| [肯德基中国 / KFC China](services/kfc-china.md) | 仅 www.kfc.com.cn 的中国官网和同主机 App 下载介绍页，不代表完整 App 流量。 | [获取地址](services/kfc-china.md#规则地址) · [查看规则](ruleset/KFCChina.yaml) |
| [番茄小说 / Fanqie Novel](services/fanqie-novel.md) | 仅 fanqienovel.com 的官网、网页阅读及 App 下载入口，不代表完整 App 流量。 | [获取地址](services/fanqie-novel.md#规则地址) · [查看规则](ruleset/FanqieNovel.yaml) |
| [麦当劳中国 / McDonald’s China](services/mcdonalds-china.md) | 仅 www.mcdonalds.com.cn 的中国官网和同主机 App 下载介绍页，不代表完整 App 流量。 | [获取地址](services/mcdonalds-china.md#规则地址) · [查看规则](ruleset/McDonaldsChina.yaml) |
| [中国移动 / China Mobile](services/china-mobile.md) | 仅 wap.10086.cn 的中国移动 App 下载入口及 WAP 掌上营业厅，不代表完整 App 流量。 | [获取地址](services/china-mobile.md#规则地址) · [查看规则](ruleset/ChinaMobile.yaml) |
| [Keep 运动健身 / Keep Fitness](services/keep-fitness.md) | 仅 www.calorietech.com 的Keep 中国官网、App 下载介绍和同主机产品页面，不代表完整 App 流量。 | [获取地址](services/keep-fitness.md#规则地址) · [查看规则](ruleset/KeepFitness.yaml) |
| [菜鸟 / Cainiao](services/cainiao.md) | 仅 newconnection.cainiao.com：菜鸟消费者公开入口、App 下载介绍和活动页面，不代表完整 App 流量。 | [获取地址](services/cainiao.md#规则地址) · [查看规则](ruleset/Cainiao.yaml) |
| [中国联通 / China Unicom](services/china-unicom.md) | 仅 wap.10010.com：中国联通移动营业厅及客户端入口，不代表完整 App 流量。 | [获取地址](services/china-unicom.md#规则地址) · [查看规则](ruleset/ChinaUnicom.yaml) |
| [网上国网 / State Grid Online](services/state-grid-online.md) | 仅 www.95598.cn：网上国网关联的 95598 公开门户，不代表完整 App 流量。 | [获取地址](services/state-grid-online.md#规则地址) · [查看规则](ruleset/StateGridOnline.yaml) |
| [懂车帝 / Dongchedi](services/dongchedi.md) | 仅 www.dongchedi.com：懂车帝官网、汽车资讯和 App 下载介绍，不代表完整 App 流量。 | [获取地址](services/dongchedi.md#规则地址) · [查看规则](ruleset/Dongchedi.yaml) |
| [七猫免费小说 / Qimao](services/qimao.md) | 仅 xiaoshuo.wtzw.com：七猫免费小说的官方 App 介绍及同主机协议入口，不代表完整 App 流量。 | [获取地址](services/qimao.md#规则地址) · [查看规则](ruleset/Qimao.yaml) |
| [腾讯新闻 / Tencent News](services/tencent-news.md) | 仅 news.qq.com：腾讯新闻公开门户和同主机客户端下载入口，不代表完整 App 流量。 | [获取地址](services/tencent-news.md#规则地址) · [查看规则](ruleset/TencentNews.yaml) |
| [星巴克中国 / Starbucks China](services/starbucks-china.md) | 仅 www.starbucks.com.cn：星巴克中国官网、移动应用入口和同主机页面，不代表完整 App 流量。 | [获取地址](services/starbucks-china.md#规则地址) · [查看规则](ruleset/StarbucksChina.yaml) |
| [大麦 / Damai](services/damai.md) | 仅 www.damai.cn：大麦官网和同主机公开页面，不代表完整 App 流量。 | [获取地址](services/damai.md#规则地址) · [查看规则](ruleset/Damai.yaml) |
| [下厨房 / Xiachufang](services/xiachufang.md) | 仅 www.xiachufang.com：下厨房官网、菜谱网页和同主机隐私政策入口，不代表完整 App 流量。 | [获取地址](services/xiachufang.md#规则地址) · [查看规则](ruleset/Xiachufang.yaml) |
| [懂球帝 / Dongqiudi](services/dongqiudi.md) | 仅 pc.dongqiudi.com：懂球帝 PC 体育内容网页和客户端介绍，不代表完整 App 流量。 | [获取地址](services/dongqiudi.md#规则地址) · [查看规则](ruleset/Dongqiudi.yaml) |
| [快递100 / Kuaidi100](services/kuaidi100.md) | 仅 www.kuaidi100.com：快递100消费者 App 对应的电脑官网，不代表完整 App 流量。 | [获取地址](services/kuaidi100.md#规则地址) · [查看规则](ruleset/Kuaidi100.yaml) |
| [智联招聘 / Zhaopin](services/zhaopin.md) | 仅 www.zhaopin.com：智联招聘官网和同主机 App 介绍，不代表完整 App 流量。 | [获取地址](services/zhaopin.md#规则地址) · [查看规则](ruleset/Zhaopin.yaml) |
| [中国电信 / China Telecom](services/china-telecom.md) | 仅 www.189.cn：中国电信网上营业厅的公开入口，不代表完整 App 流量。 | [获取地址](services/china-telecom.md#规则地址) · [查看规则](ruleset/ChinaTelecom.yaml) |
| [贝壳找房 / Beike](services/beike.md) | 仅 www.ke.com：贝壳官网与 App 下载介绍，不代表完整 App 流量。 | [获取地址](services/beike.md#规则地址) · [查看规则](ruleset/Beike.yaml) |
| [汽车之家 / Autohome](services/autohome.md) | 仅 www.autohome.com.cn：汽车之家官网、汽车资讯和选车页面的公开入口，不代表完整 App 流量。 | [获取地址](services/autohome.md#规则地址) · [查看规则](ruleset/Autohome.yaml) |
| [喜茶官网 / HEYTEA Official Website](services/heytea-go.md) | 仅 www.heytea.com：喜茶品牌官网公开入口，不是喜茶GO点单接口；不代表完整 App 流量。 | [获取地址](services/heytea-go.md#规则地址) · [查看规则](ruleset/HeyteaGo.yaml) |
| [安居客 / Anjuke](services/anjuke.md) | 仅 www.anjuke.com：安居客官网起始请求和同主机帮助中心；不代表完整 App 流量。 | [获取地址](services/anjuke.md#规则地址) · [查看规则](ruleset/Anjuke.yaml) |
| [前程无忧 / 51job](services/51job.md) | 仅 www.51job.com：前程无忧公开招聘门户的官网主机，不代表完整 App 流量。 | [获取地址](services/51job.md#规则地址) · [查看规则](ruleset/Job51.yaml) |
| [58同城 / 58 Tongcheng](services/58-tongcheng.md) | 仅 www.58.com：58同城官网初始请求和同主机城市目录，不代表完整 App 流量。 | [获取地址](services/58-tongcheng.md#规则地址) · [查看规则](ruleset/Tongcheng58.yaml) |
| [人民日报 / People's Daily](services/people-daily.md) | 仅 www.peopleapp.com：人民日报公开门户和同主机新闻、报刊等入口，不代表完整 App 流量。 | [获取地址](services/people-daily.md#规则地址) · [查看规则](ruleset/PeopleDaily.yaml) |
| [易车 / Yiche](services/yiche.md) | 仅 www.yiche.com：易车官网及同主机汽车资讯和产品入口，不代表完整 App 流量。 | [获取地址](services/yiche.md#规则地址) · [查看规则](ruleset/Yiche.yaml) |
| [中通快递 / ZTO Express](services/zto.md) | 仅 www.zto.com：官网与同主机物流服务和 App 介绍，不代表完整 App 流量。 | [获取地址](services/zto.md#规则地址) · [查看规则](ruleset/ZTO.yaml) |
| [运满满货主 / Yunmanman Shipper](services/yunmanman.md) | 仅 www.ymm56.com：运满满官网及同主机货主版和司机版介绍，不代表完整 App 流量。 | [获取地址](services/yunmanman.md#规则地址) · [查看规则](ruleset/Yunmanman.yaml) |
| [瑞幸咖啡 / Luckin Coffee](services/luckin-coffee.md) | 仅 www.lkcoffee.com：瑞幸咖啡中文官网及同主机 App 和合作业务介绍，不代表完整 App 流量。 | [获取地址](services/luckin-coffee.md#规则地址) · [查看规则](ruleset/LuckinCoffee.yaml) |
| [澎湃新闻 / The Paper](services/the-paper.md) | 仅 www.thepaper.cn：澎湃新闻官网与同主机客户端公开介绍，不代表完整 App 流量。 | [获取地址](services/the-paper.md#规则地址) · [查看规则](ruleset/ThePaper.yaml) |
| [界面新闻 / Jiemian News](services/jiemian.md) | 仅 www.jiemian.com：界面新闻官网及同主机财经资讯公开入口，不代表完整 App 流量。 | [获取地址](services/jiemian.md#规则地址) · [查看规则](ruleset/Jiemian.yaml) |
| [南方周末 / Southern Weekly](services/southern-weekly.md) | 仅 www.infzm.com：南方周末官网及同主机公开内容入口，不代表完整 App 流量。 | [获取地址](services/southern-weekly.md#规则地址) · [查看规则](ruleset/SouthernWeekly.yaml) |
| [财联社 / Cailian Press](services/cailian-press.md) | 仅 www.cls.cn：财联社官网及同主机财经快讯公开入口，不代表完整 App 流量。 | [获取地址](services/cailian-press.md#规则地址) · [查看规则](ruleset/CailianPress.yaml) |
| [第一财经 / Yicai](services/yicai.md) | 仅 www.yicai.com：第一财经官网及同主机新闻与栏目公开入口，不代表完整 App 流量。 | [获取地址](services/yicai.md#规则地址) · [查看规则](ruleset/Yicai.yaml) |
| [财新 / Caixin](services/caixin.md) | 仅 www.caixin.com：财新网主页与同主机公共入口，不代表完整 App 流量。 | [获取地址](services/caixin.md#规则地址) · [查看规则](ruleset/Caixin.yaml) |
| [豆果美食 / Douguo](services/douguo.md) | 仅 www.douguo.com：豆果美食官网和同主机的菜谱、美食社区公开页面，不代表完整 App 流量。 | [获取地址](services/douguo.md#规则地址) · [查看规则](ruleset/Douguo.yaml) |
| [瓜子二手车 / Guazi](services/guazi.md) | 仅 www.guazi.com：瓜子二手车官网及同主机车辆展示和 App 介绍入口，不代表完整 App 流量。 | [获取地址](services/guazi.md#规则地址) · [查看规则](ruleset/Guazi.yaml) |

### 支付与其他

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [阿里云盘 / AliPan](services/alipan.md) | 阿里云盘当前与兼容官网的 2 个精确公开入口主机。 | [获取地址](services/alipan.md#规则地址) · [查看规则](ruleset/AliPan.yaml) |
| [百度网盘](services/baidu-pan.md) | 百度网盘官网入口及静态资源的 2 个精确主机。 | [获取地址](services/baidu-pan.md#规则地址) · [查看规则](ruleset/BaiduPan.yaml) |
| [PayPal](services/paypal.md) | PayPal 网络服务。 | [获取地址](services/paypal.md#规则地址) · [查看规则](ruleset/PayPal_No_Resolve.yaml) |
| [Stripe](services/stripe.md) | 含 stripe 关键词的网络请求。 | [获取地址](services/stripe.md#规则地址) · [查看规则](ruleset/Stripe_No_Resolve.yaml) |
| [加密资产服务](services/crypto.md) | 上游加密资产服务集合。 | [获取地址](services/crypto.md#规则地址) · [查看规则](ruleset/Crypto_No_Resolve.yaml) |
| [加密资产网页补充](services/crypto-web.md) | 本地维护的加密资产网页补充。 | [获取地址](services/crypto-web.md#规则地址) · [查看规则](ruleset/Crypto.yaml) |
| [东方财富 / East Money](services/eastmoney.md) | 仅 www.eastmoney.com：东方财富网门户及同主机公开内容，不代表完整 App 流量。 | [获取地址](services/eastmoney.md#规则地址) · [查看规则](ruleset/EastMoney.yaml) |
| [雪球 / Xueqiu](services/xueqiu.md) | 仅 www.xueqiu.com：雪球官网主机上的公开入口，不代表完整 App 流量。 | [获取地址](services/xueqiu.md#规则地址) · [查看规则](ruleset/Xueqiu.yaml) |
| [同花顺 / Tonghuashun](services/tonghuashun.md) | 仅 m.10jqka.com.cn：同花顺 App 开发者网站指向的移动财经公开入口，不代表完整 App 流量。 | [获取地址](services/tonghuashun.md#规则地址) · [查看规则](ruleset/Tonghuashun.yaml) |

### 办公

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [WPS Office](services/wps-office.md) | WPS Office 官网与 Windows、Mac、Linux 产品入口的 4 个精确主机。 | [获取地址](services/wps-office.md#规则地址) · [查看规则](ruleset/WPSOffice.yaml) |
| [飞书 / Feishu](services/feishu.md) | 仅 www.feishu.cn 一个已核实的国内公开入口主机。 | [获取地址](services/feishu.md#规则地址) · [查看规则](ruleset/Feishu.yaml) |
| [钉钉 / DingTalk](services/dingtalk.md) | 仅 www.dingtalk.com 一个已核实的官网公开入口。 | [获取地址](services/dingtalk.md#规则地址) · [查看规则](ruleset/DingTalk.yaml) |
| [企业微信 / WeCom](services/wecom.md) | 仅 work.weixin.qq.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/wecom.md#规则地址) · [查看规则](ruleset/WeCom.yaml) |
| [腾讯会议 / Tencent Meeting](services/tencent-meeting.md) | 仅 meeting.tencent.com、meeting.qq.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/tencent-meeting.md#规则地址) · [查看规则](ruleset/TencentMeeting.yaml) |
| [网易邮箱大师 / NetEase Mail Master](services/netease-mail-master.md) | 仅 dashi.163.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/netease-mail-master.md#规则地址) · [查看规则](ruleset/NetEaseMailMaster.yaml) |
| [腾讯文档 / Tencent Docs](services/tencent-docs.md) | 仅 docs.qq.com 的官网及同主机在线文档网页，不代表完整 App 流量。 | [获取地址](services/tencent-docs.md#规则地址) · [查看规则](ruleset/TencentDocs.yaml) |
| [扫描全能王 / CamScanner](services/camscanner.md) | 仅 www.camscanner.com：扫描全能王全球官网及同主机页面，不代表完整 App 流量。 | [获取地址](services/camscanner.md#规则地址) · [查看规则](ruleset/CamScanner.yaml) |
| [石墨文档 / Shimo Docs](services/shimo.md) | 仅 shimo.im：石墨官网及同主机页面（包括 /docs/ 与旧 /doc/ 文档路径），不代表完整 App 流量。 | [获取地址](services/shimo.md#规则地址) · [查看规则](ruleset/Shimo.yaml) |
| [有道云笔记 / Youdao Note](services/youdao-note.md) | 仅 note.youdao.com：有道云笔记官网及同主机内容入口，不代表完整 App 流量。 | [获取地址](services/youdao-note.md#规则地址) · [查看规则](ruleset/YoudaoNote.yaml) |
| [讯飞听见 / iFlyRec](services/iflyrec.md) | 仅 www.iflyrec.com：讯飞听见商店所列官网与同主机智慧办公平台入口，不代表完整 App 流量。 | [获取地址](services/iflyrec.md#规则地址) · [查看规则](ruleset/IFlyRec.yaml) |

### 工具

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [夸克 / Quark](services/quark.md) | 夸克官网与官网声明的网盘门户，共 2 个精确公开入口。 | [获取地址](services/quark.md#规则地址) · [查看规则](ruleset/Quark.yaml) |
| [美图秀秀 / Meitu Xiuxiu](services/meitu-xiuxiu.md) | 仅 xiuxiu.meitu.com、www.meituxiuxiu.com 的精确公开入口，不是完整 App 分流。 | [获取地址](services/meitu-xiuxiu.md#规则地址) · [查看规则](ruleset/MeituXiuXiu.yaml) |
| [搜狗输入法手机版 / Sogou Mobile IME](services/sogou-mobile-ime.md) | 仅 shouji.sogou.com 的手机产品官网、下载介绍与帮助入口，不代表完整 App 流量。 | [获取地址](services/sogou-mobile-ime.md#规则地址) · [查看规则](ruleset/SogouMobileIME.yaml) |
| [网易有道词典 / Youdao Dictionary](services/youdao-dictionary.md) | 仅 dict.youdao.com 的网易有道同主机的公开词典、查词与网页翻译入口，不代表完整 App 流量。 | [获取地址](services/youdao-dictionary.md#规则地址) · [查看规则](ruleset/YoudaoDictionary.yaml) |
| [爱企查 / Aiqicha](services/aiqicha.md) | 仅 aiqicha.baidu.com：爱企查官网、同主机交易和公开政策入口，不代表完整 App 流量。 | [获取地址](services/aiqicha.md#规则地址) · [查看规则](ruleset/Aiqicha.yaml) |
| [墨迹天气 / Moji Weather](services/moji-weather.md) | 仅 www.moji.com：墨迹官网和同主机 App 介绍页，不代表完整 App 流量。 | [获取地址](services/moji-weather.md#规则地址) · [查看规则](ruleset/MojiWeather.yaml) |
| [百度文库 / Baidu Wenku](services/baidu-wenku.md) | 仅 wenku.baidu.com：百度文库官网和同主机文档、AI 等公开入口，不代表完整 App 流量。 | [获取地址](services/baidu-wenku.md#规则地址) · [查看规则](ruleset/BaiduWenku.yaml) |
| [QQ 浏览器 / QQ Browser](services/qq-browser.md) | 仅 browser.qq.com：QQ 浏览器官网及手机版、桌面版公开介绍，不代表完整 App 流量。 | [获取地址](services/qq-browser.md#规则地址) · [查看规则](ruleset/QQBrowser.yaml) |
| [迅雷 / Xunlei](services/xunlei.md) | 仅 www.xunlei.com：迅雷官网及同主机的公开产品介绍，不代表完整 App 流量。 | [获取地址](services/xunlei.md#规则地址) · [查看规则](ruleset/Xunlei.yaml) |
| [讯飞输入法 / iFlytek IME](services/iflytek-ime.md) | 仅 srf.xunfei.cn：讯飞输入法官网及同主机的手机版介绍，不代表完整 App 流量。 | [获取地址](services/iflytek-ime.md#规则地址) · [查看规则](ruleset/IflytekIME.yaml) |
| [腾讯微云 / Tencent Weiyun](services/weiyun.md) | 仅 www.weiyun.com：腾讯微云官网及同主机的公开帮助与协议，不代表完整 App 流量。 | [获取地址](services/weiyun.md#规则地址) · [查看规则](ruleset/Weiyun.yaml) |
| [UC 浏览器 / UC Browser](services/uc-browser.md) | 仅 www.uc.cn：UC 浏览器官网及同主机的产品介绍，不代表完整 App 流量。 | [获取地址](services/uc-browser.md#规则地址) · [查看规则](ruleset/UCBrowser.yaml) |
| [百度输入法 / Baidu IME](services/baidu-ime.md) | 仅 srf.baidu.com：百度输入法官网及同主机的公开产品、协议入口，不代表完整 App 流量。 | [获取地址](services/baidu-ime.md#规则地址) · [查看规则](ruleset/BaiduIME.yaml) |
| [百度翻译 / Baidu Translate](services/baidu-translate.md) | 仅 fanyi.baidu.com：百度翻译官网及同主机 App 介绍与服务页面，不代表完整 App 流量。 | [获取地址](services/baidu-translate.md#规则地址) · [查看规则](ruleset/BaiduTranslate.yaml) |
| [剪映 / Jianying](services/jianying.md) | 仅 www.capcut.cn：中国剪映官网及同主机移动、电脑和创作产品入口，不代表完整 App 流量。 | [获取地址](services/jianying.md#规则地址) · [查看规则](ruleset/Jianying.yaml) |
| [美颜相机 / BeautyCam](services/beautycam.md) | 仅 www.meiyan.com：美颜相机品牌官网及同主机入口，不代表完整 App 流量。 | [获取地址](services/beautycam.md#规则地址) · [查看规则](ruleset/BeautyCam.yaml) |
| [企查查 / Qichacha](services/qichacha.md) | 仅 www.qcc.com：企查查官网及同主机公开企业信息、产品和政策入口，不代表完整 App 流量。 | [获取地址](services/qichacha.md#规则地址) · [查看规则](ruleset/Qichacha.yaml) |
| [天眼查 / Tianyancha](services/tianyancha.md) | 仅 www.tianyancha.com：天眼查官方网页版及同主机公开商业查询入口，不代表完整 App 流量。 | [获取地址](services/tianyancha.md#规则地址) · [查看规则](ruleset/Tianyancha.yaml) |

### 教育

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [中国大学 MOOC / China University MOOC](services/china-university-mooc.md) | 仅 www.icourse163.org：中国大学 MOOC 官网，不代表完整 App 流量。 | [获取地址](services/china-university-mooc.md#规则地址) · [查看规则](ruleset/ChinaUniversityMOOC.yaml) |
| [得到 / Dedao](services/dedao.md) | 仅 www.dedao.cn：得到官网和同主机学习圈协议入口，不代表完整 App 流量。 | [获取地址](services/dedao.md#规则地址) · [查看规则](ruleset/Dedao.yaml) |
| [作业帮 / Zuoyebang](services/zuoyebang.md) | 仅 www.zybang.com：作业帮官网的 App 介绍和同主机产品页面，不代表完整 App 流量。 | [获取地址](services/zuoyebang.md#规则地址) · [查看规则](ruleset/Zuoyebang.yaml) |
| [百词斩 / Baicizhan](services/baicizhan.md) | 仅 www.baicizhan.com：百词斩官网和同主机产品介绍，不代表完整 App 流量。 | [获取地址](services/baicizhan.md#规则地址) · [查看规则](ruleset/Baicizhan.yaml) |
| [驾考宝典 / Jiakaobaodian](services/jiakaobaodian.md) | 仅 www.jiakaobaodian.com：驾考宝典官网主机和同主机公开学习入口，不代表完整 App 流量。 | [获取地址](services/jiakaobaodian.md#规则地址) · [查看规则](ruleset/Jiakaobaodian.yaml) |
| [小猿搜题 / Xiaoyuan Souti](services/xiaoyuan-souti.md) | 仅 www.yuansouti.com：小猿搜题官网及同主机公开介绍与历史协议入口，不代表完整 App 流量。 | [获取地址](services/xiaoyuan-souti.md#规则地址) · [查看规则](ruleset/XiaoyuanSouti.yaml) |
| [学习强国 / Xuexi Qiangguo](services/xuexi-qiangguo.md) | 仅 www.xuexi.cn：学习强国官网及同主机内容入口，不代表完整 App 流量。 | [获取地址](services/xuexi-qiangguo.md#规则地址) · [查看规则](ruleset/XuexiQiangguo.yaml) |
| [猿辅导 / Yuanfudao](services/yuanfudao.md) | 仅 www.yuanfudao.com：猿辅导官网及同主机在线教育和集团产品介绍入口，不代表完整 App 流量。 | [获取地址](services/yuanfudao.md#规则地址) · [查看规则](ruleset/Yuanfudao.yaml) |
| [高途 / Gaotu](services/gaotu.md) | 仅 www.gaotu.cn：高途官网及同主机高途 App 和集团产品公开入口，不代表完整 App 流量。 | [获取地址](services/gaotu.md#规则地址) · [查看规则](ruleset/Gaotu.yaml) |
| [扇贝单词英语版 / Shanbay Vocabulary](services/shanbay.md) | 仅 web.shanbay.com：扇贝英语官网的扇贝单词英语版介绍与学习入口，不代表完整 App 流量。 | [获取地址](services/shanbay.md#规则地址) · [查看规则](ruleset/Shanbay.yaml) |
| [墨墨背单词 / MaiMemo](services/maimemo.md) | 仅 www.maimemo.com：墨墨背单词官网及同主机公开政策与产品介绍，不代表完整 App 流量。 | [获取地址](services/maimemo.md#规则地址) · [查看规则](ruleset/MaiMemo.yaml) |
| [粉笔 / Fenbi](services/fenbi.md) | 仅 www.fenbi.com：粉笔教育官网及同主机多类考试介绍，不代表完整 App 流量。 | [获取地址](services/fenbi.md#规则地址) · [查看规则](ruleset/Fenbi.yaml) |
| [华图在线 / Huatu Online](services/huatu-online.md) | 仅 v.huatu.com：华图在线官网及同主机公开备考入口，不代表完整 App 流量。 | [获取地址](services/huatu-online.md#规则地址) · [查看规则](ruleset/HuatuOnline.yaml) |
| [网易公开课 / NetEase Open Courses](services/netease-open-courses.md) | 仅 open.163.com：网易公开课官网及同主机课程介绍，不代表完整 App 流量。 | [获取地址](services/netease-open-courses.md#规则地址) · [查看规则](ruleset/NetEaseOpenCourses.yaml) |
| [网易云课堂 / NetEase Cloud Classroom](services/netease-cloud-classroom.md) | 仅 study.163.com：网易云课堂官网及同主机公开课程与政策入口，不代表完整 App 流量。 | [获取地址](services/netease-cloud-classroom.md#规则地址) · [查看规则](ruleset/NetEaseCloudClassroom.yaml) |
| [学堂在线 / XuetangX](services/xuetangx.md) | 仅 www.xuetangx.com：学堂在线官网及同主机 App 下载介绍，不代表完整 App 流量。 | [获取地址](services/xuetangx.md#规则地址) · [查看规则](ruleset/XuetangX.yaml) |
| [洋葱学园 / Yangcong Academy](services/yangcong.md) | 仅 yangcongxueyuan.com：洋葱学园官网及同主机多产品公开介绍，不代表完整 App 流量。 | [获取地址](services/yangcong.md#规则地址) · [查看规则](ruleset/Yangcong.yaml) |
| [驾校一点通 / Jiaxiao Yidiantong](services/jiaxiao-yidiantong.md) | 仅 www.jxedt.com：驾校一点通官网及同主机驾考公开介绍，不代表完整 App 流量。 | [获取地址](services/jiaxiao-yidiantong.md#规则地址) · [查看规则](ruleset/JiaxiaoYidiantong.yaml) |
| [流利说·英语 / Liulishuo English](services/liulishuo.md) | 仅 www.liulishuo.com：流利说·英语官网及同主机多产品介绍，不代表完整 App 流量。 | [获取地址](services/liulishuo.md#规则地址) · [查看规则](ruleset/Liulishuo.yaml) |

### 安全与基础

| 服务 | 作用 | 获取 |
| --- | --- | --- |
| [隐私拦截](services/privacy.md) | 拦截现有上游隐私追踪清单中的连接。 | [获取地址](services/privacy.md#规则地址) · [查看规则](ruleset/Privacy_No_Resolve.yaml) |
| [劫持拦截](services/hijacking.md) | 现有上游劫持防护清单。 | [获取地址](services/hijacking.md#规则地址) · [查看规则](ruleset/Hijacking_No_Resolve.yaml) |
| [中国网络](services/china-max.md) | 上游中国网络综合集合。 | [获取地址](services/china-max.md#规则地址) · [查看规则](ruleset/ChinaMax_Classical_No_Resolve.yaml) |
| [本地网络](services/lan.md) | 现有局域网和保留地址规则。 | [获取地址](services/lan.md#规则地址) · [查看规则](ruleset/Lan_No_Resolve.yaml) |
<!-- SERVICE-CATALOG:END -->

## 怎么获取

1. 在上面的目录中找到服务，也可用浏览器页内搜索查找 ChatGPT、Siri 等名称。
2. 打开服务说明，复制「规则地址」下的整行 URL。
3. 需要文件内容时，点击「查看规则」在 GitHub 阅读，或打开服务页的原始文件链接保存。

复制链接和下载文件都不会修改现有配置。这里提供的是规则，不是节点订阅或完整配置。

## 常见问题

**如何选择？** 只取你需要的服务规则即可。推荐出口和范围限制写在每个服务页里；原有直连、拒绝和可选策略保持区分。

**组合规则时要注意什么？** 规则从上往下匹配，先命中的先生效。保留安全拦截优先、国际游戏先于中国游戏，以及 Siri AI 在 Apple 前、Gemini 在 Google 前。完整顺序见[有序规则](config/rules.yaml)。

**Siri AI 能解锁 Apple 智能吗？** 不能。它只选择网络出口，不改变设备、账号、销售地区或语言资格，也不保证完整覆盖；还可能影响普通 Siri/听写。

**地址打不开怎么办？** 回到服务页点击「查看规则文件」确认内容，或从原始文件链接保存。网络问题仍未解决时，请提交脱敏问题，不要上传私人配置。

## 更多说明

[高级配置参考](docs/advanced.md) · [维护指南](docs/maintainer/README.md) · [贡献](CONTRIBUTING.md) · [安全反馈](SECURITY.md)

公开文件不含节点、订阅或凭证，不收集用户流量。项目自编内容采用 [GPL-2.0](LICENSE)；上游规则保留[来源、署名和许可](THIRD_PARTY_NOTICES.md)。
