"""Tonghuashun exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tonghuashun


class TonghuashunContract(contract.PublicAppContract):
    hosts = ("m.10jqka.com.cn",)
    provider = "Tonghuashun"
    target = "📈 同花顺"
    controls = (
        "10jqka.com.cn", "www.10jqka.com.cn", "upass.10jqka.com.cn", "vote.10jqka.com.cn",
        "t.10jqka.com.cn", "data.hexin.cn", "i.thsi.cn", "s.thsi.cn",
        "thsf2e-etf-fund-catch.ai.yingfund.com", "ozone.10jqka.com.cn", "stock.10jqka.com.cn",
        "fund.10jqka.com.cn", "goodsfu.10jqka.com.cn", "news.10jqka.com.cn",
        "download.10jqka.com.cn", "job.10jqka.com.cn", "u.thsi.cn",
        "itunes.apple.com", "a.myapp.com", "a.app.qq.com", "comment.10jqka.com.cn", "hm.baidu.com",
    )
    gate = staticmethod(validate_tonghuashun)
