"""DidaChuxing exact public entry regressions."""

import public_app_contract as contract

from validate import validate_dida_chuxing


class DidaChuxingContract(contract.PublicAppContract):
    hosts = ("www.didachuxing.com",)
    provider = "DidaChuxing"
    target = "🚗 嘀嗒出行"
    controls = (
        "didachuxing.com", "web.didachuxing.com", "web-static.didachuxing.com",
        "static.didapinche.com", "www.didapinche.com", "www.didiglobal.com",
        "www.t3go.cn", "hellobike.com", "www.amap.com",
        "www.meituan.com",
        "manager.wisdomir.com",
    )
    gate = staticmethod(validate_dida_chuxing)
