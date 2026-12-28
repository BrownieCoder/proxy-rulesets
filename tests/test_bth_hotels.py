"""BTHHotels exact public entry regressions."""

import public_app_contract as contract

from validate import validate_bth_hotels


class BTHHotelsContract(contract.PublicAppContract):
    hosts = ("www.bthhotels.com",)
    provider = "BTHHotels"
    target = "🏨 首旅如家"
    controls = (
        "bthhotels.com", "activity.bthhotels.com", "api.map.baidu.com", "beian.miit.gov.cn",
        "eps.bthhotels.com", "ir.bthhotels.com", "login2.bthhotels.com", "s22.cnzz.com",
        "sl-xcx-front.homeinns.com", "webapi.amap.com", "webimgs.bthhotels.com",
        "www.beian.gov.cn", "app.homeinns.com", "apps.apple.com",
        "www.google-analytics.com", "hm.baidu.com",
    )
    gate = staticmethod(validate_bth_hotels)
