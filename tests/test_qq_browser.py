"""QQBrowser exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qq_browser


class QQBrowserContract(contract.PublicAppContract):
    hosts = ("browser.qq.com",)
    provider = "QQBrowser"
    target = "🌐 QQ 浏览器"
    controls = (
        "qq.com", "www.qq.com", "m.browser.qq.com",
        "m4.publicimg.browser.qq.com", "kandian-1258344701.file.myqcloud.com", "bak.res.qq.com",
        "rule.tencent.com", "privacy.tencent.com", "privacy.qq.com",
        "shurufa.sogou.com", "v.qq.com",
        "mb.qq.com", "res.imtt.qq.com",
    )
    gate = staticmethod(validate_qq_browser)
