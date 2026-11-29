"""Tencent Yuanbao exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tencent_yuanbao


class TencentYuanbaoContract(contract.PublicAppContract):
    hosts = ("yuanbao.tencent.com",)
    provider = "TencentYuanbao"
    target = "🤖 腾讯元宝"
    controls = (
        "tencent.com", "www.tencent.com", "open.yuanbao.tencent.com",
        "hunyuan.tencent.com", "privacy.qq.com", "sj.qq.com",
        "pp.myapp.com", "docs.qq.com", "y.qq.com",
        "static.yuanbao.tencent.com",
    )
    gate = staticmethod(validate_tencent_yuanbao)
