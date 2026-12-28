"""MaiMemo exact public entry regressions."""

import public_app_contract as contract

from validate import validate_maimemo


class MaiMemoContract(contract.PublicAppContract):
    hosts = ("www.maimemo.com",)
    provider = "MaiMemo"
    target = "🧠 墨墨背单词"
    controls = (
        "maimemo.com", "app.eduyun.cn", "tc-apis.maimemo.com", "cdn-by.maimemo.com",
        "itunes.apple.com", "api.maimemo.com", "apps.apple.com",
        "memodocs.maimemo.com", "open.maimemo.com", "accounts.maimemo.com",
        "memodocs-files.maimemo.com",
    )
    gate = staticmethod(validate_maimemo)
