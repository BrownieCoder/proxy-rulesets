"""CamScanner exact public entry regressions."""

import public_app_contract as contract

from validate import validate_camscanner


class CamScannerContract(contract.PublicAppContract):
    hosts = ("www.camscanner.com",)
    provider = "CamScanner"
    target = "📄 扫描全能王"
    controls = (
        "camscanner.com", "static-cdn.camscanner.com", "blog.camscanner.com",
        "open.camscanner.com", "v3.camscanner.com", "apps.apple.com",
    )
    gate = staticmethod(validate_camscanner)
