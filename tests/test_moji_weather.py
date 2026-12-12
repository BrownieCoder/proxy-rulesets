"""MojiWeather exact public entry regressions."""

import public_app_contract as contract

from validate import validate_moji_weather


class MojiWeatherContract(contract.PublicAppContract):
    hosts = ("www.moji.com",)
    provider = "MojiWeather"
    target = "🌦 墨迹天气"
    controls = (
        "moji.com", "html5.moji.com", "tianqi.moji.com",
        "w3-cdn-files.moji.com", "oss4bpc.moji.com", "www.mojicb.com",
        "h5tq.moji.com", "download.moji001.com", "designer.moji.com",
        "miniweb.cntv.cn",
    )
    gate = staticmethod(validate_moji_weather)
