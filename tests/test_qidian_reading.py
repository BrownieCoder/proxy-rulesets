"""QidianReading exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qidian_reading


class QidianReadingContract(contract.PublicAppContract):
    hosts = ("www.qidian.com",)
    provider = "QidianReading"
    target = "📖 起点读书"
    controls = (
        "qidian.com", "m.qidian.com", "acts.qidian.com",
        "ataru.qidian.com", "passport.qidian.com", "pay.qidian.com",
        "img1.qidian.com", "bookcover.yuewen.com", "qdfepccdn.yuewen.com",
        "www.qdmm.com", "www.yuewen.com", "hm.baidu.com",
        "c.qidian.com",
    )
    gate = staticmethod(validate_qidian_reading)
