"""XuexiQiangguo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_xuexi_qiangguo


class XuexiQiangguoContract(contract.PublicAppContract):
    hosts = ("www.xuexi.cn",)
    provider = "XuexiQiangguo"
    target = "📖 学习强国"
    controls = (
        "h5.xuexi.cn", "im-pages.xuexi.cn", "bootcdn.xuexi.cn",
        "long-term-cache.xuexi.cn", "xuexi.cn", "apps.apple.com",
        "www.zybang.com",
        "login.xuexi.cn", "article.xuexi.cn", "open.xuexi.cn",
    )
    gate = staticmethod(validate_xuexi_qiangguo)
