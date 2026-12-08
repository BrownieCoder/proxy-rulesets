"""HelloBike exact public entry regressions."""

import public_app_contract as contract

from validate import validate_hellobike


class HelloBikeContract(contract.PublicAppContract):
    hosts = ("hellobike.com",)
    provider = "HelloBike"
    target = "🚲 哈啰"
    controls = (
        "www.hellobike.com", "m.hellobike.com", "www.hello-inc.com",
        "m1.hllinks.com", "hellobike.zhiye.com", "www.didiglobal.com",
        "www.t3go.cn", "www.meituan.com", "www.ctrip.com",
        "www.wjx.top",
    )
    gate = staticmethod(validate_hellobike)
