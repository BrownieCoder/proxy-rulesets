"""Tuniu exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tuniu


class TuniuContract(contract.PublicAppContract):
    hosts = ("www.tuniu.com",)
    provider = "Tuniu"
    target = "🧭 途牛旅游"
    controls = (
        "tuniu.com", "m.tuniu.com", "weibo.com",
        "apps.apple.com", "www.mafengwo.cn", "www.ctrip.com",
        "www.qunar.com",
        "help.tuniu.com", "passport.tuniu.com",
    )
    gate = staticmethod(validate_tuniu)
