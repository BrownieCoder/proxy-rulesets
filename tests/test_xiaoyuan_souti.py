"""XiaoyuanSouti exact public entry regressions."""

import public_app_contract as contract

from validate import validate_xiaoyuan_souti


class XiaoyuanSoutiContract(contract.PublicAppContract):
    hosts = ("www.yuansouti.com",)
    provider = "XiaoyuanSouti"
    target = "📚 小猿搜题"
    controls = (
        "xyst.yuanfudao.com", "solar.fbcontent.cn", "beian.miit.gov.cn",
        "apps.apple.com", "yuansouti.com", "www.yuanfudao.com",
        "www.yuantiku.com", "www.zybang.com",
        "solar-online.oss-cn-beijing.aliyuncs.com",
    )
    gate = staticmethod(validate_xiaoyuan_souti)
