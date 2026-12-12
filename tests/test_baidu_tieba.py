"""BaiduTieba exact public entry regressions."""

import public_app_contract as contract

from validate import validate_baidu_tieba


class BaiduTiebaContract(contract.PublicAppContract):
    hosts = ("tieba.baidu.com",)
    provider = "BaiduTieba"
    target = "💬 百度贴吧"
    controls = (
        "baidu.com", "www.baidu.com", "tb1.bdstatic.com",
        "passport.baidu.com", "wappass.baidu.com", "tiebapic.baidu.com",
        "map.baidu.com", "pan.baidu.com", "aiqicha.baidu.com",
    )
    gate = staticmethod(validate_baidu_tieba)
