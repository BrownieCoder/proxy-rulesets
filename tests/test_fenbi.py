"""Fenbi exact public entry regressions."""

import public_app_contract as contract

from validate import validate_fenbi


class FenbiContract(contract.PublicAppContract):
    hosts = ("www.fenbi.com",)
    provider = "Fenbi"
    target = "🖊️ 粉笔"
    controls = (
        "fenbi.com", "depot.fenbi.com", "ircn.fenbi.com", "spa.fenbi.com", "beijing.fenbi.com",
        "shanghai.fenbi.com", "guangdong.fenbi.com", "jiangsu.fenbi.com", "zhejiang.fenbi.com",
        "sichuan.fenbi.com", "fb.fbstatic.cn", "nodestatic.fbstatic.cn", "webapi.fenbi.com",
        "keapi.fenbi.com", "weibo.com", "apps.apple.com",
    )
    gate = staticmethod(validate_fenbi)
