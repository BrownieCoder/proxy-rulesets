"""ZTO exact public entry regressions."""

import public_app_contract as contract

from validate import validate_zto


class ZTOContract(contract.PublicAppContract):
    hosts = ("www.zto.com",)
    provider = "ZTO"
    target = "📦 中通快递"
    controls = (
        "zto.com", "api.map.baidu.com", "beian.miit.gov.cn", "cdn.dingxiang-inc.com", "en.zto.com",
        "fscdn.zto.com", "hm.baidu.com", "res.wx.qq.com", "tuxi.com", "www.zto-airlines.com",
        "www.zto56.com", "www.ztocc.com", "www.ztocwst.com", "www.ztofinance.com",
        "www.ztoglobal.com", "www.ztopay.com.cn", "ztozy.com", "yundadan-im-extend.zto.com",
        "apps.apple.com",
    )
    gate = staticmethod(validate_zto)
