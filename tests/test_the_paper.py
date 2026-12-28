"""ThePaper exact public entry regressions."""

import public_app_contract as contract

from validate import validate_the_paper


class ThePaperContract(contract.PublicAppContract):
    hosts = ("www.thepaper.cn",)
    provider = "ThePaper"
    target = "📰 澎湃新闻"
    controls = (
        "thepaper.cn", "m.thepaper.cn", "imgpai.thepaper.cn", "apps.apple.com", "o.alicdn.com",
        "v.yunaq.com", "www.sixthtone.com", "www.pai-tech.net", "www.ipshanghai.cn",
        "www.douyin.com", "weibo.com", "beian.miit.gov.cn",
        "audios.thepaper.cn", "cloudvideo.thepaper.cn", "app.thepaper.cn", "image.thepaper.cn",
        "hm.baidu.com",
    )
    gate = staticmethod(validate_the_paper)
