"""Liulishuo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_liulishuo


class LiulishuoContract(contract.PublicAppContract):
    hosts = ("www.liulishuo.com",)
    provider = "Liulishuo"
    target = "🗣️ 流利说·英语"
    controls = (
        "liulishuo.com", "hybrid.liulishuo.com", "cdn.llscdn.com", "faas.llscdn.com",
        "terms.liulishuo.com", "xiezuo.liulishuo.com", "weibo.com", "www.12377.cn",
        "www.shjbzx.cn", "apps.apple.com", "cc-b.llscdn.com",
        "m.liulishuo.com", "lls-payment.liulishuo.com", "pt.liulishuo.com",
        "www.google-analytics.com", "static.hotjar.com",
    )
    gate = staticmethod(validate_liulishuo)
