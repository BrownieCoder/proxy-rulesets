"""Weiyun exact public entry regressions."""

import public_app_contract as contract

from validate import validate_weiyun


class WeiyunContract(contract.PublicAppContract):
    hosts = ("www.weiyun.com",)
    provider = "Weiyun"
    target = "☁️ 腾讯微云"
    controls = (
        "weiyun.com", "img.weiyun.com", "www.tencent.com",
        "docs.qq.com", "imgcache.qq.com", "qzonestyle.gtimg.cn",
        "kf.qq.com", "cloud.tencent.com", "www.qq.com",
        "pan.baidu.com", "www.alipan.com",
        "ui.ptlogin2.weiyun.com",
    )
    gate = staticmethod(validate_weiyun)
