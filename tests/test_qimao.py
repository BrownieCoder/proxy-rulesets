"""Qimao exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qimao


class QimaoContract(contract.PublicAppContract):
    hosts = ("xiaoshuo.wtzw.com",)
    provider = "Qimao"
    target = "🐱 七猫免费小说"
    controls = (
        "wtzw.com", "www.wtzw.com", "download.wtzw.com",
        "cdn.wtzw.com", "cdn-front-global.wtzw.com", "www.qimao.com",
        "zuozhe.qimao.com", "cdn-front.qimao.com", "weread.qq.com",
        "fanqienovel.com",
    )
    gate = staticmethod(validate_qimao)
