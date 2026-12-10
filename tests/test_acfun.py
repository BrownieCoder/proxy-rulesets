"""AcFun exact public entry regressions."""

import public_app_contract as contract

from validate import validate_acfun


class AcFunContract(contract.PublicAppContract):
    hosts = ("www.acfun.cn",)
    provider = "AcFun"
    target = "📺 AcFun"
    controls = (
        "acfun.cn", "m.acfun.cn", "open.app.acfun.cn",
        "ali-imgs.acfun.cn", "h1.static.yximgs.com", "cdnfile.aixifan.com",
        "cdn.aixifan.com", "www.kuaishou.com", "www.bilibili.com",
        "www.douyu.com", "www.huya.com",
        "live.acfun.cn", "member.acfun.cn",
        "imgs.aixifan.com",
    )
    gate = staticmethod(validate_acfun)
