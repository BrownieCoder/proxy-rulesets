"""TencentComics exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tencent_comics


class TencentComicsContract(contract.PublicAppContract):
    hosts = ("ac.qq.com",)
    provider = "TencentComics"
    target = "📚 腾讯动漫"
    controls = (
        "m.ac.qq.com", "mobile.ac.qq.com", "actencent.qq.com",
        "gtimgcdn.ac.qq.com", "manhua.acimg.cn", "v.qq.com",
        "film.qq.com", "privacy.qq.com", "y.qq.com",
        "weibo.com",
    )
    gate = staticmethod(validate_tencent_comics)
