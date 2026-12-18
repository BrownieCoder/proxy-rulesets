"""QingtingFM exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qingting_fm


class QingtingFMContract(contract.PublicAppContract):
    hosts = ("www.qtfm.cn",)
    provider = "QingtingFM"
    target = "🎧 蜻蜓FM"
    controls = (
        "www.qingting.fm", "sss.qingting.fm", "sss.qtfm.cn",
        "admin.qingting.fm", "open.qingting.fm", "pic.qtfm.cn",
        "m.qtfm.cn", "pay.qtfm.cn",
        "qingting.fm", "m.qingting.fm",
    )
    gate = staticmethod(validate_qingting_fm)
