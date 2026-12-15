"""Suning exact public entry regressions."""

import public_app_contract as contract

from validate import validate_suning


class SuningContract(contract.PublicAppContract):
    hosts = ("www.suning.com",)
    provider = "Suning"
    target = "🛍️ 苏宁易购"
    controls = (
        "suning.com", "sale.suning.com", "reg.suning.com",
        "passport.suning.com", "my.suning.com", "order.suning.com",
        "shopping.suning.com", "product.suning.com", "search.suning.com",
        "res.suning.cn", "image1.suning.cn",
        "list.suning.com", "rxf.suning.com",
    )
    gate = staticmethod(validate_suning)
