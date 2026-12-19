"""Jiakaobaodian exact public entry regressions."""

import public_app_contract as contract

from validate import validate_jiakaobaodian


class JiakaobaodianContract(contract.PublicAppContract):
    hosts = ("www.jiakaobaodian.com",)
    provider = "Jiakaobaodian"
    target = "🚗 驾考宝典"
    controls = (
        "jiakaobaodian.com", "m.jiakaobaodian.com", "laofuzi.kakamobi.com",
        "web-resource.mucang.cn", "cstaticdun.126.net", "webapi.amap.com",
        "cdn.bootcdn.net", "jiaxiaozhijia.image.mucang.cn", "jiaxiaozhijia.mc-cdn.cn",
        "sass-shop.jiakaobaodian.com", "saas-shop.jiakaobaodian.com", "qiye.jiakaobaodian.com",
        "sun.jiakaobaodian.com", "edu.jiakaobaodian.com",
    )
    gate = staticmethod(validate_jiakaobaodian)
