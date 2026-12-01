"""Tencent News exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tencent_news


class TencentNewsContract(contract.PublicAppContract):
    hosts = ("news.qq.com",)
    provider = "TencentNews"
    target = "📰 腾讯新闻"
    controls = (
        "qq.com", "i.news.qq.com", "mat1.gtimg.com", "inews.gtimg.com",
        "r.inews.qq.com", "new.qq.com", "privacy.qq.com",
        "film.qq.com", "video.qq.com", "v.qq.com",
        "yuanbao.tencent.com",
    )
    gate = staticmethod(validate_tencent_news)
