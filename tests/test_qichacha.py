"""Qichacha exact public entry regressions."""

import public_app_contract as contract

from validate import validate_qichacha


class QichachaContract(contract.PublicAppContract):
    hosts = ("www.qcc.com",)
    provider = "Qichacha"
    target = "🏢 企查查"
    controls = (
        "qcc.com", "apph5.qcc.com", "qcc-static.qcc.com", "news.qcc.com", "top.qcc.com",
        "m.qcc.com", "pro.qcc.com", "openapi.qcc.com", "aml.qcc.com", "www.qcckyc.com",
        "www.qcclegal.com", "help.qcc.com", "www.biaozhaozhao.com", "co-image.qichacha.com",
        "eciapp-img.qichacha.com", "beian.miit.gov.cn", "aiqicha.baidu.com",
        "www.tianyancha.com",
        "b.qcc.com", "up.qcc.com", "agent.qcc.com",
    )
    gate = staticmethod(validate_qichacha)
