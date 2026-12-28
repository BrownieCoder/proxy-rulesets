"""Yicai exact public entry regressions."""

import public_app_contract as contract

from validate import validate_yicai


class YicaiContract(contract.PublicAppContract):
    hosts = ("www.yicai.com",)
    provider = "Yicai"
    target = "📈 第一财经"
    controls = (
        "yicai.com", "m.yicai.com", "imgcdn.yicai.com", "liuyan.www.gov.cn", "o.alicdn.com",
        "www.googletagmanager.com", "developer.umeng.com", "www.zhihu.com", "apps.apple.com",
        "audiocdn.yicai.com", "vms1.yicai.com", "ycalvod.yicai.com", "wenhai.yicai.com",
    )
    gate = staticmethod(validate_yicai)
