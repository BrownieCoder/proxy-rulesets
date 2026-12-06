"""Maimai exact public entry regressions."""

import public_app_contract as contract

from validate import validate_maimai


class MaimaiContract(contract.PublicAppContract):
    hosts = ("maimai.cn",)
    provider = "Maimai"
    target = "💼 脉脉"
    controls = (
        "www.maimai.cn", "m.maimai.cn", "h3.maimai.cn",
        "i9.taou.com", "s.taou.com", "maimai.jobs.feishu.cn",
        "www.zhipin.com", "www.zhaopin.com", "www.liepin.com",
        "mp.weixin.qq.com",
    )
    gate = staticmethod(validate_maimai)
