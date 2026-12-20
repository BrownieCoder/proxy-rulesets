"""Jianying exact public entry regressions."""

import public_app_contract as contract

from validate import validate_jianying


class JianyingContract(contract.PublicAppContract):
    hosts = ("www.capcut.cn",)
    provider = "Jianying"
    target = "🎬 剪映"
    controls = (
        "lv.ulikecam.com", "lf3-lv-buz.vlabstatic.com", "lf3-s.vlabstatic.com",
        "ipolyfill-origin.bytedance.com", "p11-seeyou-cn.byteimg.com", "p16-seeyou-sg.ibyteimg.com",
        "jimeng.jianying.com", "www.jianying.com", "www.capcut.com",
        "lf9-cdn-tos.draftstatic.com", "lf26-cdn-tos.draftstatic.com", "sf1-cdn-tos.douyinstatic.com",
        "bytedance.larkoffice.com",
    )
    gate = staticmethod(validate_jianying)
