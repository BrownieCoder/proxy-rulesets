"""HainanAirlines exact public entry regressions."""

import public_app_contract as contract

from validate import validate_hainan_airlines


class HainanAirlinesContract(contract.PublicAppContract):
    hosts = ("www.hnair.com",)
    provider = "HainanAirlines"
    target = "✈️ 海南航空"
    controls = (
        "hnair.com", "ccgn.hnair.com", "csp.hnair.com", "dkh.hnair.com", "espb2b.hnair.com",
        "ffp.hnair.com", "gt.hnair.com", "im.hnair.com", "m.hnair.com", "new.hnair.com",
        "recruitment.hnair.com", "trip.hnair.com", "www.hainanairlines.com", "www.hnacargo.com",
        "www.hongkongairlines.com", "www.tianjin-air.com", "wza.hnair.com", "zzgq.hnair.com",
        "apps.apple.com",
        "search.hnair.com", "www.wepoints.com.cn", "www.jdair.net", "www.luckyair.net",
        "www.westair.cn", "www.fuzhou-air.cn",
    )
    gate = staticmethod(validate_hainan_airlines)
