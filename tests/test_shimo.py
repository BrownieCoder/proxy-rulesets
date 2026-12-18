"""Shimo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_shimo


class ShimoContract(contract.PublicAppContract):
    hosts = ("shimo.im",)
    provider = "Shimo"
    target = "📄 石墨文档"
    controls = (
        "www.shimo.im", "shimo.net", "open.shimo.im",
        "as.smgv.cn", "h5.dingtalk.com", "app.mokahr.com",
        "weibo.com",
        "uploader.shimo.im", "ws.shimo.im",
    )
    gate = staticmethod(validate_shimo)
