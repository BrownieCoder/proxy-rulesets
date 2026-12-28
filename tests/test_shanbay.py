"""Shanbay exact public entry regressions."""

import public_app_contract as contract

from validate import validate_shanbay


class ShanbayContract(contract.PublicAppContract):
    hosts = ("web.shanbay.com",)
    provider = "Shanbay"
    target = "🐚 扇贝单词英语版"
    controls = (
        "shanbay.com", "www.shanbay.com", "assets.baydn.com", "assets0.baydn.com",
        "media-image1.baydn.com", "apiv3.shanbay.com", "sa.shanbay.com", "sentry.17bdc.com",
        "apps.apple.com",
        "apm.shanbay.com", "17bdc.com", "static.baydn.com",
    )
    gate = staticmethod(validate_shanbay)
