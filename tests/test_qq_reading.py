"""QQReading exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qq_reading


class QQReadingContract(contract.PublicAppContract):
    hosts = ("book.qq.com",)
    provider = "QQReading"
    target = "📚 QQ阅读"
    controls = (
        "ih5.reader.qq.com", "yuedu.reader.qq.com", "ubook.reader.qq.com",
        "write.qq.com", "help.yuewen.com", "jubao.yuewen.com",
        "ywloginstatic.yuewen.com", "wbook.qq.com",
        "www.yuewen.com",
    )
    gate = staticmethod(validate_qq_reading)
