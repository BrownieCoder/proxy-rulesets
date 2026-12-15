"""MiguMusic exact public entry regressions."""

import public_app_contract as contract

from validate import validate_migu_music


class MiguMusicContract(contract.PublicAppContract):
    hosts = ("music.migu.cn",)
    provider = "MiguMusic"
    target = "🎧 咪咕音乐"
    controls = (
        "migu.cn", "www.migu.cn", "passport.migu.cn",
        "www.miguvideo.com", "y.qq.com", "www.kugou.com",
        "y.migu.cn",
    )
    gate = staticmethod(validate_migu_music)
