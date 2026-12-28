"""HuatuOnline exact public entry regressions."""

import public_app_contract as contract

from validate import validate_huatu_online


class HuatuOnlineContract(contract.PublicAppContract):
    hosts = ("v.huatu.com",)
    provider = "HuatuOnline"
    target = "📝 华图在线"
    controls = (
        "huatu.com", "www.huatu.com", "m.huatu.com", "m.v.huatu.com", "cq.huatu.com",
        "js.huatu.com", "gd.huatu.com", "ha.huatu.com", "u3.huatu.com", "p.htwx.net",
        "o.alicdn.com", "edu.163.com", "edu.qq.com", "learning.sohu.com", "apps.apple.com",
        "he.huatu.com", "sx.huatu.com", "jl.huatu.com", "nmg.huatu.com", "fj.huatu.com",
        "gs.huatu.com", "wap.cmpassport.com",
    )
    gate = staticmethod(validate_huatu_online)
