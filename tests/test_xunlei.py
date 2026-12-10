"""Xunlei exact public entry regressions."""

import public_app_contract as contract

from validate import validate_xunlei


class XunleiContract(contract.PublicAppContract):
    hosts = ("www.xunlei.com",)
    provider = "Xunlei"
    target = "⚡ 迅雷"
    controls = (
        "xunlei.com", "mobile.xunlei.com", "pc.xunlei.com",
        "vip.xunlei.com", "i.xunlei.com", "xlpan.xunlei.com",
        "video.xunlei.com", "youxi.xunlei.com", "open.xunlei.com",
        "open.thunderurl.com", "down.sandai.net", "hm.baidu.com",
        "mac.xunlei.com", "nas.xunlei.com",
        "tv.xunlei.com", "xmp.down.sandai.net",
    )
    gate = staticmethod(validate_xunlei)
