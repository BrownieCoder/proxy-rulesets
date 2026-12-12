"""Zhaopin exact public entry regressions."""

import public_app_contract as contract

from validate import validate_zhaopin


class ZhaopinContract(contract.PublicAppContract):
    hosts = ("www.zhaopin.com",)
    provider = "Zhaopin"
    target = "💼 智联招聘"
    controls = (
        "zhaopin.com", "m.zhaopin.com", "rd6.zhaopin.com",
        "webapp.zhaopin.com", "passport.zhaopin.com", "ai.zhaopin.com",
        "xiaoyuan.zhaopin.com", "fecdn4.zhaopin.cn", "fecdn5.zhaopin.cn",
        "maimai.cn", "www.zhipin.com",
        "dianping.zhaopin.com", "zq.zhaopin.com",
    )
    gate = staticmethod(validate_zhaopin)
