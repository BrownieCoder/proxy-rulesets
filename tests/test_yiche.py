"""Yiche exact public entry regressions."""

import public_app_contract as contract

from validate import validate_yiche


class YicheContract(contract.PublicAppContract):
    hosts = ("www.yiche.com",)
    provider = "Yiche"
    target = "🚗 易车"
    controls = (
        "yiche.com", "app.yiche.com", "m.yiche.com", "i.yiche.com", "car.yiche.com",
        "v.yiche.com", "news.yiche.com", "baa.yiche.com", "www.bitauto.com",
        "i.m.yiche.com", "h5mp.yiche.com", "image.bitautoimg.com", "static1.bitautoimg.com",
        "www.autohome.com.cn", "www.dongchedi.com",
    )
    gate = staticmethod(validate_yiche)
