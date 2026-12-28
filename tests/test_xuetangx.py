"""XuetangX exact public entry regressions."""

import public_app_contract as contract

from validate import validate_xuetangx


class XuetangXContract(contract.PublicAppContract):
    hosts = ("www.xuetangx.com",)
    provider = "XuetangX"
    target = "🏫 学堂在线"
    controls = (
        "xuetangx.com", "next.xuetangx.com", "proxt-cdn.xuetangx.com", "qn-c27.xuetangx.com",
        "s.xuetangx.com", "static-cdn.xuetangx.com", "storagecdn.xuetangx.com",
        "fe-static-yuketang.yuketang.cn", "cdn.mathjax.org", "res.wx.qq.com", "apps.apple.com",
        "qn-next.xuetangx.com", "hzau.yuketang.cn", "sycm.yuketang.cn",
    )
    gate = staticmethod(validate_xuetangx)
