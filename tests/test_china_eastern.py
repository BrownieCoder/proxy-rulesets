"""ChinaEastern exact public entry regressions."""

import public_app_contract as contract

from validate import validate_china_eastern


class ChinaEasternContract(contract.PublicAppContract):
    hosts = ("www.ceair.com",)
    provider = "ChinaEastern"
    target = "✈️ 中国东方航空"
    controls = (
        "ceair.com", "ecactivity.ceair.com", "global.ceair.com", "activity.ceair.com",
        "m.ceair.com", "easternmiles.ceair.com", "g.alicdn.com", "o.alicdn.com",
        "blocksrc.haplat.net",
        "i.ceair.com", "ecresource.ceair.com", "webapi.amap.com", "b2m.ceair.com",
        "globalgt.ceair.com",
    )
    gate = staticmethod(validate_china_eastern)
