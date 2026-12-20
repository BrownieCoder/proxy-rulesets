"""Meipian exact public entry regressions."""

import public_app_contract as contract

from validate import validate_meipian


class MeipianContract(contract.PublicAppContract):
    hosts = ("www.meipian.cn",)
    provider = "Meipian"
    target = "📝 美篇"
    controls = (
        "www.jianpian.cn", "ss2.meipian.me", "www.meipian8.cn",
        "weibo.com", "ss-system-mpvolc.ivwen.com", "player.youku.com",
        "beian.miit.gov.cn", "www.12377.cn", "meipian.cn",
        "ss-mpvolc.meipian.me", "www.umeng.com", "www.csjplatform.com",
        "yunxin.163.com", "reg.163.com",
    )
    gate = staticmethod(validate_meipian)
