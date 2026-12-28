"""Yangcong exact public entry regressions."""

import public_app_contract as contract

from validate import validate_yangcong


class YangcongContract(contract.PublicAppContract):
    hosts = ("yangcongxueyuan.com",)
    provider = "Yangcong"
    target = "🧅 洋葱学园"
    controls = (
        "www.yangcongxueyuan.com", "www.yangcong345.com", "yangcong345.com", "fp.yangcong345.com",
        "school.yangcongxueyuan.com", "o67yc4vxc.qnssl.com", "apps.apple.com",
        "sdk.zhugeio.com", "zgsdk.zhugeio.com",
    )
    gate = staticmethod(validate_yangcong)
