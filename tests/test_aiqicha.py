"""Aiqicha exact public entry regressions."""

import public_app_contract as contract

from validate import validate_aiqicha


class AiqichaContract(contract.PublicAppContract):
    hosts = ("aiqicha.baidu.com",)
    provider = "Aiqicha"
    target = "🏢 爱企查"
    controls = (
        "www.baidu.com", "passport.baidu.com", "wappass.baidu.com",
        "api.baidu.com", "xinpub.cdn.bcebos.com", "dlswbr.baidu.com",
        "sofire.bdstatic.com", "hm.baidu.com", "map.baidu.com",
        "pan.baidu.com", "tieba.baidu.com",
    )
    gate = staticmethod(validate_aiqicha)
