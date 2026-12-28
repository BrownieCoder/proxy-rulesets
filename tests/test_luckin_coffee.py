"""LuckinCoffee exact public entry regressions."""

import public_app_contract as contract

from validate import validate_luckin_coffee


class LuckinCoffeeContract(contract.PublicAppContract):
    hosts = ("www.lkcoffee.com",)
    provider = "LuckinCoffee"
    target = "☕ 瑞幸咖啡"
    controls = (
        "lkcoffee.com", "beian.miit.gov.cn", "corp.lkcoffee.com", "investor.lkcoffee.com",
        "s2.luckincoffeecdn.com", "unpkg.luckincoffeecdn.com", "www.beian.gov.cn",
        "m.lkcoffee.com", "apps.apple.com",
        "wap.luckincoffeecdn.com", "res.wx.qq.com", "hm.baidu.com",
    )
    gate = staticmethod(validate_luckin_coffee)
