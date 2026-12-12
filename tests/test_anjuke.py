"""Anjuke exact public entry regressions."""

import public_app_contract as contract

from validate import validate_anjuke


class AnjukeContract(contract.PublicAppContract):
    hosts = ("www.anjuke.com",)
    provider = "Anjuke"
    target = "🏠 安居客"
    controls = (
        "anjuke.com", "shanghai.anjuke.com", "beijing.anjuke.com",
        "m.anjuke.com", "mobile.anjuke.com", "pages.anjuke.com",
        "pages.anjukestatic.com", "bj.fang.anjuke.com", "bj.zu.anjuke.com",
        "about.anjuke.com", "biz.anjuke.com", "www.58.com",
        "anquan-security.anjuke.com",
    )
    gate = staticmethod(validate_anjuke)
