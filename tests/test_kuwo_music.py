"""KuwoMusic exact public entry regressions."""

import public_app_contract as contract

from validate import validate_kuwo_music


class KuwoMusicContract(contract.PublicAppContract):
    hosts = ("www.kuwo.cn",)
    provider = "KuwoMusic"
    target = "🎵 酷我音乐"
    controls = (
        "kuwo.cn", "m.kuwo.cn", "vip1.kuwo.cn",
        "y.qq.com", "www.kugou.com", "music.163.com",
        "i.kuwo.cn",
    )
    gate = staticmethod(validate_kuwo_music)
