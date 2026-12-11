"""Xueqiu exact public entry regressions."""

import public_app_contract as contract

from validate import validate_xueqiu


class XueqiuContract(contract.PublicAppContract):
    hosts = ("www.xueqiu.com",)
    provider = "Xueqiu"
    target = "📊 雪球"
    controls = (
        "xueqiu.com", "xqimg.imedao.com", "api.xueqiu.com",
        "stock.xueqiu.com", "fd.xueqiu.com", "danjuanapp.com",
        "www.eastmoney.com", "quote.eastmoney.com", "apps.apple.com",
        "www.10jqka.com.cn",
        "www.danjuanfunds.com", "www.danjuanapp.com", "danjuanfunds.com",
    )
    gate = staticmethod(validate_xueqiu)
