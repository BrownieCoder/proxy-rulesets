"""Dedao exact public entry regressions."""

import public_app_contract as contract

from validate import validate_dedao


class DedaoContract(contract.PublicAppContract):
    hosts = ("www.dedao.cn",)
    provider = "Dedao"
    target = "📚 得到"
    controls = (
        "dedao.cn", "m.igetget.com", "imgcdn-1.umiwi.com",
        "piccdn2.umiwi.com",
        "zt.igetget.com", "imgcdn.umiwi.com", "staticcdn.igetget.com",
        "piccdn.igetget.com", "cdn2.luojilab.com", "www.icourse163.org",
        "weread.qq.com",
    )
    gate = staticmethod(validate_dedao)
