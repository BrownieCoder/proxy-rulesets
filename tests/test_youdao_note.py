"""YoudaoNote exact public entry regressions."""

import public_app_contract as contract

from validate import validate_youdao_note


class YoudaoNoteContract(contract.PublicAppContract):
    hosts = ("note.youdao.com",)
    provider = "YoudaoNote"
    target = "📝 有道云笔记"
    controls = (
        "www.youdao.com", "co.youdao.com", "artifact.lx.netease.com",
        "youdaonote.qiyukf.com", "mail.163.com", "qiye.163.com",
        "waimao.163.com", "dict.youdao.com",
        "itunes.apple.com", "weibo.com",
    )
    gate = staticmethod(validate_youdao_note)
