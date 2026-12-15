"""ZhishiXingqiu exact public entry regressions."""

import public_app_contract as contract

from validate import validate_zhishixingqiu


class ZhishiXingqiuContract(contract.PublicAppContract):
    hosts = ("www.zsxq.com",)
    provider = "ZhishiXingqiu"
    target = "🌟 知识星球"
    controls = (
        "zsxq.com", "wx.zsxq.com", "garden.zsxq.com",
        "doc.zsxq.com", "cs.zsxq.com", "security.zsxq.com",
        "support.zsxq.com", "wj.qq.com", "a.app.qq.com",
        "apps.apple.com", "appgallery.huawei.com",
    )
    gate = staticmethod(validate_zhishixingqiu)
