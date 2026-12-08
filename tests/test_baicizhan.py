"""Baicizhan exact public entry regressions."""

import public_app_contract as contract

from validate import validate_baicizhan


class BaicizhanContract(contract.PublicAppContract):
    hosts = ("www.baicizhan.com",)
    provider = "Baicizhan"
    target = "📖 百词斩"
    controls = (
        "baicizhan.com", "passport.baicizhan.com", "learn.baicizhan.com",
        "7n.bczcdn.com", "vol-v6.bczcdn.com", "activity.baicizhan.com",
        "company.baicizhan.com", "danciji.baicizhan.com", "reading.baicizhan.com",
        "pie.baicizhan.com", "www.zybang.com", "www.icourse163.org",
        "jinshuju.com", "weibo.com",
    )
    gate = staticmethod(validate_baicizhan)
