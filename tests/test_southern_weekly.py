"""SouthernWeekly exact public entry regressions."""

import public_app_contract as contract

from validate import validate_southern_weekly


class SouthernWeeklyContract(contract.PublicAppContract):
    hosts = ("www.infzm.com",)
    provider = "SouthernWeekly"
    target = "🗞️ 南方周末"
    controls = (
        "infzm.com", "csr.infzm.com", "images.infzm.com", "passport.infzm.com", "www.nfpeople.com",
        "www.oeeee.com", "www.southcn.com", "at.alicdn.com", "s96.cnzz.com", "weibo.com",
        "www.21jingji.com", "beian.miit.gov.cn",
        "static.nfzmy.com", "open.weixin.qq.com", "connect.qq.com", "open.weibo.com",
        "developer.umeng.com",
    )
    gate = staticmethod(validate_southern_weekly)
