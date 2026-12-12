"""HeyteaGo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_heytea_go


class HeyteaGoContract(contract.PublicAppContract):
    hosts = ("www.heytea.com",)
    provider = "HeyteaGo"
    target = "🍵 喜茶官网"
    controls = (
        "heytea.com", "go.cdn.heytea.com", "www-cos-cdn.heytea.com",
        "static.heytea.com", "static-cos-cashier.heytea.com", "account.heytea.com",
        "apps.apple.com", "www.starbucks.com.cn", "www.luckincoffee.com",
    )
    gate = staticmethod(validate_heytea_go)
