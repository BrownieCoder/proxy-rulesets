"""Umetrip exact public entry regressions."""

import public_app_contract as contract

from validate import validate_umetrip


class UmetripContract(contract.PublicAppContract):
    hosts = ("www.umetrip.com",)
    provider = "Umetrip"
    target = "🛫 航旅纵横"
    controls = (
        "umetrip.com", "www.umetrip.com.cn", "umetrip.com.cn",
        "static.umetrip.com", "www.travelsky.com", "www.travelsky.com.cn",
        "www.variflight.com", "www.ctrip.com", "www.qunar.com",
        "www.12306.cn",
    )
    gate = staticmethod(validate_umetrip)
