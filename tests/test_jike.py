"""Jike exact public entry regressions."""

import public_app_contract as contract

from validate import validate_jike


class JikeContract(contract.PublicAppContract):
    hosts = ("www.okjike.com",)
    provider = "Jike"
    target = "💡 即刻"
    controls = (
        "okjike.com", "m.okjike.com", "post.okjike.com", "web.okjike.com", "post.jellow.club",
        "cdn.jellow.site", "cdnv2.ruguoapp.com", "static.codefuture.top", "mp.weixin.qq.com",
        "weibo.com", "zhuanlan.zhihu.com", "jinshuju.net", "apps.apple.com",
        "fcncu101lzhf.jobs.feishu.cn", "www.shjbzx.cn",
    )
    gate = staticmethod(validate_jike)
