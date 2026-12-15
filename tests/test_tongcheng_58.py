"""Tongcheng58 exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tongcheng_58


class Tongcheng58Contract(contract.PublicAppContract):
    hosts = ("www.58.com",)
    provider = "Tongcheng58"
    target = "🏙️ 58同城"
    controls = (
        "58.com", "hk.58.com", "bj.58.com",
        "helps.58.com", "c.58cdn.com.cn", "down.58.com",
        "tracklog.58.com", "passport.58.com", "www.anjuke.com",
        "post.58.com", "jianli.58.com",
    )
    gate = staticmethod(validate_tongcheng_58)
