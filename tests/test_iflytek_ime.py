"""IflytekIME exact public entry regressions."""

import public_app_contract as contract

from validate import validate_iflytek_ime


class IflytekIMEContract(contract.PublicAppContract):
    hosts = ("srf.xunfei.cn",)
    provider = "IflytekIME"
    target = "⌨️ 讯飞输入法"
    controls = (
        "xunfei.cn", "www.xunfei.cn", "x.xunfei.cn",
        "www.iflytek.com", "s1.voicecloud.cn", "hm.baidu.com",
        "beian.miit.gov.cn", "www.beian.gov.cn", "apps.apple.com",
        "ime.sogou.com",
        "www.iflyrec.com",
    )
    gate = staticmethod(validate_iflytek_ime)
