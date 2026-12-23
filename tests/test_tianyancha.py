"""Tianyancha exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tianyancha


class TianyanchaContract(contract.PublicAppContract):
    hosts = ("www.tianyancha.com",)
    provider = "Tianyancha"
    target = "🏢 天眼查"
    controls = (
        "tianyancha.com", "static.tianyancha.com", "m.tianyancha.com", "cdn.tianyancha.com",
        "capi.tianyancha.com", "napi-huawei.tianyancha.com", "tyc-fe-cdn.tianyancha.com",
        "www.jindidata.com", "www.tianyanqifu.com", "www.qcc.com", "app.mokahr.com",
        "lbsyun.baidu.com", "sitemap.tianyancha.com",
        "app.tianyancha.com", "mpro.tianyancha.com", "pro.tianyancha.com", "open.tianyancha.com",
        "cache.tianyancha.com", "kfzhx.tianyancha.com",
    )
    gate = staticmethod(validate_tianyancha)
