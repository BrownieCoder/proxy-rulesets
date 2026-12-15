"""MiguVideo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_migu_video


class MiguVideoContract(contract.PublicAppContract):
    hosts = ("www.miguvideo.com",)
    provider = "MiguVideo"
    target = "📺 咪咕视频"
    controls = (
        "miguvideo.com", "m.miguvideo.com", "pcdown.miguvideo.com",
        "passport.migu.cn", "kf.migu.cn", "img.cmvideo.cn",
        "www.migu.cn", "music.migu.cn",
        "wapx.cmvideo.cn",
    )
    gate = staticmethod(validate_migu_video)
