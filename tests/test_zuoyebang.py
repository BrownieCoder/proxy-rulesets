"""Zuoyebang exact public entry regressions."""

import public_app_contract as contract

from validate import validate_zuoyebang


class ZuoyebangContract(contract.PublicAppContract):
    hosts = ("www.zybang.com",)
    provider = "Zuoyebang"
    target = "📚 作业帮"
    controls = (
        "zybang.com", "m.zybang.com", "www.zuoyebang.com.cn",
        "base-vue.zuoyebang.com", "gth5.zuoyebang.com", "qb.zuoyebang.com",
        "xfe.cdnjtzy.com", "app-version.cdnjtzy.com", "plat-h5.cdnjtzy.com",
        "www.icourse163.org", "www.dedao.cn",
    )
    gate = staticmethod(validate_zuoyebang)
