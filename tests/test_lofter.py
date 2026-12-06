"""LOFTER exact public entry regressions."""

import public_app_contract as contract

from validate import validate_lofter


class LOFTERContract(contract.PublicAppContract):
    hosts = ("www.lofter.com",)
    provider = "LOFTER"
    target = "🎨 网易 LOFTER"
    controls = (
        "lofter.com", "lofter.lf127.net", "urswebzj.nosdn.127.net",
        "easyreadfs.nosdn.127.net", "s6.music.126.net", "l.bst.126.net",
        "gb.corp.163.com", "login.163.com", "mail.163.com",
        "music.163.com",
        "i.lofter.com", "imglf.lf127.net", "imglf1.lf127.net",
    )
    gate = staticmethod(validate_lofter)
