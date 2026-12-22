"""Yuanfudao exact public entry regressions."""

import public_app_contract as contract

from validate import validate_yuanfudao


class YuanfudaoContract(contract.PublicAppContract):
    hosts = ("www.yuanfudao.com",)
    provider = "Yuanfudao"
    target = "📚 猿辅导"
    controls = (
        "m.yuanfudao.com", "www.yuanfudaosuyang.com", "www.yuansouti.com", "banmaaike.com",
        "xiaoyuankousuan.com", "yfdpc.fbcontent.cn", "mkta.fbcontent.cn", "yuanfudao.com",
        "www.ybccode.com", "www.haitunzixi.com", "apphub.fbcontent.cn", "itunes.apple.com",
    )
    gate = staticmethod(validate_yuanfudao)
