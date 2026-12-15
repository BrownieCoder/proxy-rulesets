"""WeSing exact public entry regressions."""

import public_app_contract as contract

from validate import validate_wesing


class WeSingContract(contract.PublicAppContract):
    hosts = ("kg.qq.com",)
    provider = "WeSing"
    target = "🎤 全民K歌"
    controls = (
        "y.qq.com", "c.y.qq.com", "www.qq.com",
        "zc.qq.com", "weixin.qq.com", "www.kugou.com",
        "gdc.kg.qq.com",
    )
    gate = staticmethod(validate_wesing)
