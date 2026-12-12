"""Kuaikan exact public entry regressions."""

import public_app_contract as contract

from validate import validate_kuaikan


class KuaikanContract(contract.PublicAppContract):
    hosts = ("www.kuaikanmanhua.com",)
    provider = "Kuaikan"
    target = "📖 快看漫画"
    controls = (
        "kuaikanmanhua.com", "static3w.kuaikanmanhua.com", "h5.kuaikanmanhua.com",
        "kkmh.com", "m.kuaikanmanhua.com",
        "houyi.kkmh.com", "f2.kkmh.com", "tn1-f2.kkmh.com",
        "hs1-f2.v3mh.com", "www.bilibili.com", "www.qidian.com",
        "ac.qq.com",
    )
    gate = staticmethod(validate_kuaikan)
