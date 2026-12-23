"""NetEaseYanxuan exact public entry regressions."""

import public_app_contract as contract

from validate import validate_netease_yanxuan


class NetEaseYanxuanContract(contract.PublicAppContract):
    hosts = ("you.163.com",)
    provider = "NetEaseYanxuan"
    target = "🛍️ 网易严选"
    controls = (
        "m.you.163.com", "cs.you.163.com", "nos.netease.com", "yanxuan-item.nosdn.127.net",
        "yanxuan-sdk.nosdn.127.net", "yanxuan-static.nosdn.127.net", "yanxuan.nosdn.127.net",
        "res.wx.qq.com", "ucmp-static.sf-express.com", "163.com", "www.163.com", "music.163.com",
        "act.you.163.com", "ka.you.163.com", "b.you.163.com",
    )
    gate = staticmethod(validate_netease_yanxuan)
