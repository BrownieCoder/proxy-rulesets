"""MaoerFM exact public entry regressions."""

import public_app_contract as contract

from validate import validate_maoer_fm


class MaoerFMContract(contract.PublicAppContract):
    hosts = ("www.missevan.com",)
    provider = "MaoerFM"
    target = "🎧 猫耳FM"
    # Public /rule/{privacy,duty,vip-agreement,privacy-hk} on link.missevan.com
    # redirect to www.missevan.com/page/rule/...: the first host stays separate,
    # and the exact target host covers the policy texts of both app editions.
    controls = (
        "missevan.com", "link.missevan.com", "fm.missevan.com",
        "s1.hdslb.com", "s1.maoercdn.com", "www.qtfm.cn",
        "www.ximalaya.com",
    )
    gate = staticmethod(validate_maoer_fm)
