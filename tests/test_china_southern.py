"""ChinaSouthern exact public entry regressions."""

import public_app_contract as contract

from validate import validate_china_southern


class ChinaSouthernContract(contract.PublicAppContract):
    hosts = ("www.csair.com",)
    provider = "ChinaSouthern"
    target = "✈️ 中国南方航空"
    controls = (
        "csair.com", "m.csair.com", "b2c.csair.com", "extra.csair.com", "trip.csair.com",
        "skypearl.csair.com", "btrip.csair.com", "feedback.csair.com", "icc.csair.com",
        "api.map.baidu.com", "g.alicdn.com", "o.alicdn.com",
        "subscribe.csair.com", "hotel.csair.com", "visa.csair.com", "itunes.apple.com",
    )
    gate = staticmethod(validate_china_southern)
