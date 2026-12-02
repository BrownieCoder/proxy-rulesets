"""Damai exact public entry regressions."""

import public_app_contract as contract

from validate import validate_damai


class DamaiContract(contract.PublicAppContract):
    hosts = ("www.damai.cn",)
    provider = "Damai"
    target = "🎫 大麦"
    controls = (
        "damai.cn", "m.damai.cn", "help.damai.cn",
        "passport.damai.cn", "orders.damai.cn", "search.damai.cn",
        "detail.damai.cn", "item.damai.cn",
        "t.damai.cn", "g.alicdn.com", "gw.alicdn.com",
        "img.alicdn.com", "terms.alicdn.com",
    )
    gate = staticmethod(validate_damai)
