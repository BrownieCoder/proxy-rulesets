"""CaocaoChuxing exact public entry regressions."""

import public_app_contract as contract

from validate import validate_caocao_chuxing


class CaocaoChuxingContract(contract.PublicAppContract):
    hosts = ("www.caocao.com.cn",)
    provider = "CaocaoChuxing"
    target = "🚕 曹操出行"
    controls = (
        "caocao.com.cn", "www.caocaokeji.cn", "mobile.caocaokeji.cn",
        "cdncc-frontend.caocaokeji.cn", "ccimgs.oss.aliyuncs.com", "web.vipcaocao.com",
        "www.geelytravel.com", "ir.caocao.com.cn", "www.caocaoglobal.com",
        "mcp.caocaokeji.cn",
    )
    gate = staticmethod(validate_caocao_chuxing)
