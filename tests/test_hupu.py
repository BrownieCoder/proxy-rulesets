"""Hupu exact public entry regressions."""

import public_app_contract as contract

from validate import validate_hupu


class HupuContract(contract.PublicAppContract):
    hosts = ("www.hupu.com",)
    provider = "Hupu"
    target = "🏀 虎扑"
    controls = (
        "hupu.com", "m.hupu.com", "mobile.hupu.com",
        "bbs.hupu.com", "nba.hupu.com", "soccer.hupu.com",
        "i11.hoopchina.com.cn", "activity-static.hoopchina.com.cn", "activity-static.hupu.com",
        "cba.hupu.com",
    )
    gate = staticmethod(validate_hupu)
