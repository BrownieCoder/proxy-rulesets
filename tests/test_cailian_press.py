"""CailianPress exact public entry regressions."""

import public_app_contract as contract

from validate import validate_cailian_press


class CailianPressContract(contract.PublicAppContract):
    hosts = ("www.cls.cn",)
    provider = "CailianPress"
    target = "📈 财联社"
    controls = (
        "cls.cn", "image.cls.cn", "cdnjs.cls.cn", "wwwjs.cls.cn", "fisbaobei.ifcert.cn",
        "www.zhipin.com", "www.shjbzx.cn", "beian.miit.gov.cn", "www.beian.gov.cn",
        "open.weixin.qq.com", "m.weibo.cn", "developer.huawei.com",
        "m.cls.cn", "iav.cailianpress.com", "api3.cls.cn", "img.cls.cn", "image.cailianpress.com",
    )
    gate = staticmethod(validate_cailian_press)
