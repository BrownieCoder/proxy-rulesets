"""Alibaba1688 exact public entry regressions."""

import public_app_contract as contract

from validate import validate_market_1688


class Alibaba1688Contract(contract.PublicAppContract):
    hosts = ("www.1688.com",)
    provider = "Alibaba1688"
    target = "🛍️ 1688"
    controls = (
        "1688.com", "m.1688.com", "at.alicdn.com",
        "g.alicdn.com", "img.alicdn.com", "o.alicdn.com",
        "gm.mmstat.com", "log.mmstat.com", "terms.alicdn.com",
        "114.1688.com", "rule.1688.com",
    )
    gate = staticmethod(validate_market_1688)
