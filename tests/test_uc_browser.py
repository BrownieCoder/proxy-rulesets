"""UCBrowser exact public entry regressions."""

import public_app_contract as contract

from validate import validate_uc_browser


class UCBrowserContract(contract.PublicAppContract):
    hosts = ("www.uc.cn",)
    provider = "UCBrowser"
    target = "🔎 UC 浏览器"
    controls = (
        "uc.cn", "terms.alicdn.com", "cs-center.uc.cn",
        "peco-img.uc.cn", "image.uc.cn", "images.uc.cn",
        "g.alicdn.com", "www.ucweb.com", "weibo.com",
        "track.uc.cn", "px-intl.ucweb.com", "browser.qq.com",
        "drive.uc.cn",
    )
    gate = staticmethod(validate_uc_browser)
