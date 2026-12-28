"""Jiemian exact public entry regressions."""

import public_app_contract as contract

from validate import validate_jiemian


class JiemianContract(contract.PublicAppContract):
    hosts = ("www.jiemian.com",)
    provider = "Jiemian"
    target = "🗞️ 界面新闻"
    controls = (
        "jiemian.com", "a.jiemian.com", "en.jiemian.com", "img.jiemian.com", "res.jiemian.com",
        "news.qq.com", "news.sohu.com", "news.baidu.com", "wallstreetcn.com", "36kr.com",
        "weibo.com", "www.12377.cn", "beian.miit.gov.cn",
        "passport.jiemian.com", "www.eastmoney.com", "www.toutiao.com", "www.cls.cn",
    )
    gate = staticmethod(validate_jiemian)
