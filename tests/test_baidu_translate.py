"""BaiduTranslate exact public entry regressions."""

import public_app_contract as contract

from validate import validate_baidu_translate


class BaiduTranslateContract(contract.PublicAppContract):
    hosts = ("fanyi.baidu.com",)
    provider = "BaiduTranslate"
    target = "🌐 百度翻译"
    controls = (
        "fanyi-app.baidu.com", "fanyi-cdn.cdn.bcebos.com", "passport.baidu.com",
        "wefan.baidu.com", "weibo.com", "www.baidu.com",
        "apps.apple.com",
        "fanyi-api.baidu.com", "appgallery.huawei.com",
    )
    gate = staticmethod(validate_baidu_translate)
