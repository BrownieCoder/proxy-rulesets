"""XPeng exact public entry regressions."""

import public_app_contract as contract

from validate import validate_xpeng


class XPengContract(contract.PublicAppContract):
    hosts = ("www.xiaopeng.com",)
    provider = "XPeng"
    target = "🚗 小鹏汽车"
    controls = (
        "xiaopeng.com", "bbs.xiaopeng.com", "beian.miit.gov.cn", "cn.aridge.com",
        "events.xiaopeng.com", "ir.xiaopeng.com", "s.xiaopeng.com", "security.xiaopeng.com",
        "sip.xiaopeng.com", "store.xiaopeng.com", "vd.xiaopeng.com", "weibo.com",
        "www.beian.gov.cn", "xiaopeng.jobs.feishu.cn", "xps01.xiaopeng.com", "apps.apple.com",
        "xps11.xiaopeng.com",
    )
    gate = staticmethod(validate_xpeng)
