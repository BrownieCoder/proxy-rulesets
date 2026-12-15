"""Zhuanzhuan exact public entry regressions."""

import public_app_contract as contract

from validate import validate_zhuanzhuan


class ZhuanzhuanContract(contract.PublicAppContract):
    hosts = ("www.zhuanzhuan.com",)
    provider = "Zhuanzhuan"
    target = "♻️ 转转"
    controls = (
        "zhuanzhuan.com", "m.zhuanzhuan.com", "app.zhuanzhuan.com",
        "s1.zhuanstatic.com", "www.goofish.com", "www.jd.com",
        "img.58cdn.com.cn",
    )
    gate = staticmethod(validate_zhuanzhuan)
