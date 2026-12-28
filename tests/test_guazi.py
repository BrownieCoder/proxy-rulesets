"""Guazi exact public entry regressions."""

import public_app_contract as contract

from validate import validate_guazi


class GuaziContract(contract.PublicAppContract):
    hosts = ("www.guazi.com",)
    provider = "Guazi"
    target = "🚗 瓜子二手车"
    controls = (
        "guazi.com", "m.guazi.com", "ar.guazi.com", "cs.guazi.com", "de.guazi.com", "en.guazi.com",
        "es.guazi.com", "fr.guazi.com", "pl.guazi.com", "pt.guazi.com", "ru.guazi.com",
        "hm.baidu.com", "image-pub.guazistatic.com", "image-public.guazistatic.com",
        "sta.guazistatic.com", "zero-page.guazi.com", "apps.apple.com",
        "lf1-cdn-tos.bytegoofy.com", "zhanzhang.baidu.com",
    )
    gate = staticmethod(validate_guazi)
