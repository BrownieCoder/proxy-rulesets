"""Qunar exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qunar


class QunarContract(contract.PublicAppContract):
    hosts = ("www.qunar.com",)
    provider = "Qunar"
    target = "✈️ 去哪儿旅行"
    controls = (
        "qunar.com", "touch.qunar.com", "user.qunar.com",
        "flight.qunar.com", "hotel.qunar.com", "train.qunar.com",
        "dujia.qunar.com", "piao.qunar.com", "tuan.qunar.com",
        "help.qunar.com", "qimgs.qunarzz.com", "source.qunarzz.com",
        "bus.qunar.com", "travelnews.qunar.com", "travel.qunar.com",
        "www.ctrip.com", "www.12306.cn",
    )
    gate = staticmethod(validate_qunar)
