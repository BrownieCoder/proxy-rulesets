"""EastMoney exact public entry regressions."""

import public_app_contract as contract

from validate import validate_eastmoney


class EastMoneyContract(contract.PublicAppContract):
    hosts = ("www.eastmoney.com",)
    provider = "EastMoney"
    target = "📈 东方财富"
    controls = (
        "eastmoney.com", "www.18.com.cn", "emuserh5.eastmoney.com",
        "about.eastmoney.com", "quote.eastmoney.com", "guba.eastmoney.com",
        "i.eastmoney.com", "fund.eastmoney.com", "acttg.eastmoney.com",
        "qs.dfcfw.com", "marketing.dfcfs.com",
    )
    gate = staticmethod(validate_eastmoney)
