"""KugouMusic exact public entry regressions."""

import public_app_contract as contract

from validate import validate_kugou_music


class KugouMusicContract(contract.PublicAppContract):
    hosts = ("www.kugou.com",)
    provider = "KugouMusic"
    target = "🎵 酷狗音乐"
    controls = (
        "kugou.com", "download.kugou.com", "m.kugou.com",
        "activity.kugou.com", "vip.kugou.com", "fanxing.kugou.com",
        "5sing.kugou.com", "tui.kugou.com", "pulu.kugou.com",
        "mp.tencentmusic.com", "y.qq.com", "www.kuwo.cn",
        "imgessl.kugou.com", "staticssl.kugou.com", "login-user.kugou.com",
    )
    gate = staticmethod(validate_kugou_music)
