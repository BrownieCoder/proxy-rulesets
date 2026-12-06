"""Soul exact public entry regressions."""

import public_app_contract as contract

from validate import validate_soul


class SoulContract(contract.PublicAppContract):
    hosts = ("www.soulapp.cn",)
    provider = "Soul"
    target = "💬 Soul"
    controls = (
        "soulapp.cn", "app.soulapp.cn", "home.soulapp.cn",
        "china-img.soulapp.cn", "s1-cdn.soulapp.cn", "official-cdn.soulapp.cn",
        "themis.soulapp.cn", "www.lofter.com", "weibo.com",
        "weixin.qq.com",
        "soulapp.jobs.feishu.cn",
    )
    gate = staticmethod(validate_soul)
