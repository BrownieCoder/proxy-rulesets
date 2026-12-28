"""LiAuto exact public entry regressions."""

import public_app_contract as contract

from validate import validate_li_auto


class LiAutoContract(contract.PublicAppContract):
    hosts = ("www.lixiang.com",)
    provider = "LiAuto"
    target = "🚙 理想汽车"
    controls = (
        "lixiang.com", "beian.miit.gov.cn", "ir.lixiang.com", "p.ampmake.com", "s.ampmake.com",
        "weibo.com", "www.beian.gov.cn", "apps.apple.com",
        "api-web.lixiang.com", "live-status.ampmake.com",
    )
    gate = staticmethod(validate_li_auto)
