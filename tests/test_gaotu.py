"""Gaotu exact public entry regressions."""

import public_app_contract as contract

from validate import validate_gaotu


class GaotuContract(contract.PublicAppContract):
    hosts = ("www.gaotu.cn",)
    provider = "Gaotu"
    target = "📚 高途"
    controls = (
        "gaotu.cn", "interactive.gaotu.cn", "static.gaotu.cn", "m.gaotu.cn", "gongkao.gaotu.cn",
        "kaoyan.gaotu.cn", "job.gaotu.cn", "gsx.investorroom.com", "i.gsxcdn.com", "gtoss.gsxcdn.com",
        "www.wenzaizhibo.com", "cstaticdun.126.net", "g.alicdn.com", "static.tongdun.net",
        "apps.apple.com",
    )
    gate = staticmethod(validate_gaotu)
