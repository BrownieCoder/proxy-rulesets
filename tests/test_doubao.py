"""Doubao exact public entry regressions."""

import public_app_contract as contract

from validate import validate_doubao


class DoubaoContract(contract.PublicAppContract):
    hosts = ("www.doubao.com",)
    provider = "Doubao"
    target = "🤖 豆包"
    controls = (
        "doubao.com", "mail.doubao.com", "lf-flow-web-cdn.doubao.com",
        "www.bytedance.com",
        "seed.bytedance.com", "www.volcengine.com", "www.douyin.com",
        "yuanbao.tencent.com", "chat.deepseek.com",
    )
    gate = staticmethod(validate_doubao)
