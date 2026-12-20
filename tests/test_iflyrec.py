"""IFlyRec exact public entry regressions."""

import public_app_contract as contract

from validate import validate_iflyrec


class IFlyRecContract(contract.PublicAppContract):
    hosts = ("www.iflyrec.com",)
    provider = "IFlyRec"
    target = "🎙️ 讯飞听见"
    controls = (
        "huixie.iflyrec.com", "meeting.iflyrec.com", "www.iflytranslate.com",
        "tongchuan.iflyrec.com", "yizhi.iflyrec.com", "m.iflyrec.com",
        "account.xunfei.cn", "static.iflyrec.com", "hm.baidu.com",
        "logconf.iflytek.com",
    )
    gate = staticmethod(validate_iflyrec)
