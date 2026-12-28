"""Douguo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_douguo


class DouguoContract(contract.PublicAppContract):
    hosts = ("www.douguo.com",)
    provider = "Douguo"
    target = "🥗 豆果美食"
    controls = (
        "douguo.com", "m.douguo.com", "passport.douguo.com", "cp1.douguo.com", "i1.douguo.com",
        "tx1.douguo.com", "web198.daix.cn", "www.360kuai.com", "credit.szfw.org",
        "beian.miit.gov.cn", "www.beian.gov.cn", "apps.apple.com",
        "hm.baidu.com", "zz.bdstatic.com", "push.zhanzhang.baidu.com",
    )
    gate = staticmethod(validate_douguo)
