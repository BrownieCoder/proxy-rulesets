"""BaiduWenku exact public entry regressions."""

import public_app_contract as contract

from validate import validate_baidu_wenku


class BaiduWenkuContract(contract.PublicAppContract):
    hosts = ("wenku.baidu.com",)
    provider = "BaiduWenku"
    target = "📚 百度文库"
    controls = (
        "wkstatic.bdimg.com", "edu-wenku.bdimg.com", "hm.baidu.com",
        "tanbi.baidu.com", "wk.baidu.com", "passport.baidu.com",
        "wappass.baidu.com", "www.baidu.com", "map.baidu.com",
        "pan.baidu.com",
        "converter.baidu.com", "box.baidu.com",
    )
    gate = staticmethod(validate_baidu_wenku)
