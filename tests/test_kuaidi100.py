"""Kuaidi100 exact public entry regressions."""

import public_app_contract as contract

from validate import validate_kuaidi100


class Kuaidi100Contract(contract.PublicAppContract):
    hosts = ("www.kuaidi100.com",)
    provider = "Kuaidi100"
    target = "📦 快递100"
    controls = (
        "kuaidi100.com", "m.kuaidi100.com", "api.kuaidi100.com",
        "poll.kuaidi100.com", "b.kuaidi100.com", "www.sf-express.com",
        "www.yto.net.cn", "www.zto.com", "www.sto.cn",
        "www.jd.com",
        "sso.kuaidi100.com", "buyer.kuaidi100.com",
        "cdn.kuaidi100.com", "wx.kuaidi100.com",
    )
    gate = staticmethod(validate_kuaidi100)
