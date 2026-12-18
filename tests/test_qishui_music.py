"""QishuiMusic exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qishui_music


class QishuiMusicContract(contract.PublicAppContract):
    hosts = ("qishui.douyin.com",)
    provider = "QishuiMusic"
    target = "🎵 汽水音乐"
    controls = (
        "luna-web.douyin.com", "www.qishui.com", "music.douyin.com",
        "creator.douyin.com", "lf-luna-release.qishui.com", "lf-luna.qishui.com",
        "lf3-cdn-tos.bytescm.com", "p26-luna.douyinpic.com",
        "ipolyfill.edge-byted.com",
    )
    gate = staticmethod(validate_qishui_music)
