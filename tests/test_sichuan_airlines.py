"""SichuanAirlines exact public entry regressions."""

import public_app_contract as contract

from validate import validate_sichuan_airlines


class SichuanAirlinesContract(contract.PublicAppContract):
    hosts = ("www.sichuanair.com",)
    provider = "SichuanAirlines"
    target = "✈️ 四川航空"
    controls = (
        "sichuanair.com", "app.gpticket.org", "beian.miit.gov.cn", "bid.sichuanair.com",
        "flights.sichuanair.com", "news.sichuanair.com", "s.sichuanair.com", "salg-sichuanair.com",
        "serviceapp.sichuanair.com", "shop40741053.m.youzan.com", "vip.sichuanair.com",
        "weibo.com", "www.beian.gov.cn", "zhaopin.sichuanair.com", "m.sichuanair.com",
        "apps.apple.com",
        "global.sichuanair.com", "rcs.sichuanair.com",
    )
    gate = staticmethod(validate_sichuan_airlines)
