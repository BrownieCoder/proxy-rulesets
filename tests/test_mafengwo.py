"""Mafengwo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_mafengwo


class MafengwoContract(contract.PublicAppContract):
    hosts = ("www.mafengwo.cn",)
    provider = "Mafengwo"
    target = "🧭 马蜂窝"
    controls = (
        "mafengwo.cn", "m.mafengwo.cn", "p1-q.mafengwo.net",
        "images.mafengwo.net", "apps.apple.com", "www.tuniu.com",
        "www.ctrip.com",
        "fengsheng.mafengwo.cn", "w.mafengwo.cn",
    )
    gate = staticmethod(validate_mafengwo)
