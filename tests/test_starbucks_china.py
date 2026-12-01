"""Starbucks China exact public entry regressions."""

import public_app_contract as contract

from validate import validate_starbucks_china


class StarbucksChinaContract(contract.PublicAppContract):
    hosts = ("www.starbucks.com.cn",)
    provider = "StarbucksChina"
    target = "☕ 星巴克中国"
    controls = (
        "starbucks.com.cn", "www.starbucks.com", "roastery.starbucks.com.cn",
        "artwork.starbucks.com.cn", "www-static.chinacdn.starbucks.com.cn", "active.starbucks.com.cn",
        "bff.starbucks.com.cn", "res.wx.qq.com", "starbucks.tmall.com",
        "starbucks.m.tmall.com", "m.app.so.com", "itunes.apple.com",
        "tb.cn", "www.nestle.com.cn",
        "www.kfc.com.cn", "www.mcdonalds.com.cn",
    )
    gate = staticmethod(validate_starbucks_china)
