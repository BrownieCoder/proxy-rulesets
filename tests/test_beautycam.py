"""BeautyCam exact public entry regressions."""

import public_app_contract as contract

from validate import validate_beautycam


class BeautyCamContract(contract.PublicAppContract):
    hosts = ("www.meiyan.com",)
    provider = "BeautyCam"
    target = "📷 美颜相机"
    controls = (
        "meiyan.meipai.com", "pro.meitu.com", "www.meitu.com",
        "xiuxiu.meitu.com", "wink.meitu.com", "kaipai.com",
        "yunxiu.meitu.com", "pc.meitu.com", "hr.meitu.com",
        "meiyan.com", "meiyan.meitu.com", "eve.meitu.com",
        "mcp.meitu.com",
    )
    gate = staticmethod(validate_beautycam)
