"""BaiduIME exact public entry regressions."""

import public_app_contract as contract

from validate import validate_baidu_ime


class BaiduIMEContract(contract.PublicAppContract):
    hosts = ("srf.baidu.com",)
    provider = "BaiduIME"
    target = "⌨️ 百度输入法"
    controls = (
        "shurufa.baidu.com", "privacy.baidu.com", "www.baidu.com",
        "hm.baidu.com", "wiki.connect.qq.com", "support.weixin.qq.com",
        "open.weibo.com", "wap.cmpassport.com",
        "e.189.cn", "msv6.wosms.cn",
    )
    gate = staticmethod(validate_baidu_ime)
