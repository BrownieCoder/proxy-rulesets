"""Caixin exact public entry regressions."""

import public_app_contract as contract

from validate import validate_caixin


class CaixinContract(contract.PublicAppContract):
    hosts = ("www.caixin.com",)
    provider = "Caixin"
    target = "📰 财新"
    controls = (
        "caixin.com", "corp.caixin.com", "m.caixin.com", "m.corp.caixin.com", "m.nei.caixin.com",
        "mobile.caixin.com", "download.caixin.com", "finance.caixin.com", "economy.caixin.com",
        "stock.caixin.com", "blog.caixin.com", "en.caixin.com", "weekly.caixin.com",
        "user.caixin.com", "mall.caixin.com", "img.caixin.com", "files.caixin.com",
        "cxdata.caixin.com", "entities.caixin.com", "www.caixinglobal.com", "caixindata.com",
        "gateway.caixin.com", "tjs.sjs.sinajs.cn", "dup.baidustatic.com",
    )
    gate = staticmethod(validate_caixin)
