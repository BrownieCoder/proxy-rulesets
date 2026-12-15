"""Toutiao exact public entry regressions."""

import public_app_contract as contract

from validate import validate_toutiao


class ToutiaoContract(contract.PublicAppContract):
    hosts = ("www.toutiao.com",)
    provider = "Toutiao"
    target = "📰 今日头条"
    controls = (
        "toutiao.com", "mp.toutiao.com", "unpkg.byted-static.com",
        "sf3-cdn-tos.douyinstatic.com", "ttwid.bytedance.com", "lf9-cdn-tos.draftstatic.com",
        "lf3-cdn-tos.draftstatic.com", "news.qq.com",
        "m.toutiao.com",
    )
    gate = staticmethod(validate_toutiao)
