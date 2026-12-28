"""Yunmanman exact public entry regressions."""

import public_app_contract as contract

from validate import validate_yunmanman


class YunmanmanContract(contract.PublicAppContract):
    hosts = ("www.ymm56.com",)
    provider = "Yunmanman"
    target = "🚚 运满满货主"
    controls = (
        "ymm56.com", "beian.miit.gov.cn", "imagecdn.ymm56.com", "jobs.fulltruckalliance.com",
        "m.ymm56.com", "qiye.ymm56.com", "static.ymm56.com", "www.12377.cn", "www.beian.gov.cn",
        "www.fulltruckalliance.com", "www.ymm-ccl.com", "static.56qq.com", "apps.apple.com",
        "mbd.baidu.com", "haokan.baidu.com", "v.qq.com", "image.ymm56.com",
        "ymm.oss-cn-hangzhou.aliyuncs.com", "maliang.ymm56.com",
    )
    gate = staticmethod(validate_yunmanman)
