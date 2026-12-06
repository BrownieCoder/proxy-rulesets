"""T3Go exact public entry regressions."""

import public_app_contract as contract

from validate import validate_t3_go


class T3GoContract(contract.PublicAppContract):
    hosts = ("www.t3go.cn",)
    provider = "T3Go"
    target = "🚕 T3 出行"
    controls = (
        "t3go.cn", "static.t3go.cn", "tx-t3propublic.t3go.cn",
        "shanghu.t3go.cn",
        "www.didiglobal.com", "map.baidu.com", "www.amap.com",
        "www.meituan.com", "www.ctrip.com", "m.ly.com",
    )
    gate = staticmethod(validate_t3_go)
