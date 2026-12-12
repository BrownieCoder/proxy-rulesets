"""LizhiFM exact public entry regressions."""

import public_app_contract as contract

from validate import validate_lizhi_fm


class LizhiFMContract(contract.PublicAppContract):
    hosts = ("www.lizhi.fm",)
    provider = "LizhiFM"
    target = "🎙️ 荔枝"
    controls = (
        "lizhi.fm", "short.lizhi.fm", "www.lizhiinc.com",
        "lizhi2021.jobs.feishu.cn", "nj.lizhi.fm", "www.lzpipi.com",
        "m.lizhifm.com", "www.xiaoyuzhoufm.com", "www.ximalaya.com",
        "apps.apple.com",
        "m.lzpipi.com",
    )
    gate = staticmethod(validate_lizhi_fm)
