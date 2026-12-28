"""JiaxiaoYidiantong exact public entry regressions."""

import public_app_contract as contract

from validate import validate_jiaxiao_yidiantong


class JiaxiaoYidiantongContract(contract.PublicAppContract):
    hosts = ("www.jxedt.com",)
    provider = "JiaxiaoYidiantong"
    target = "🚘 驾校一点通"
    controls = (
        "jxedt.com", "muses.jxedt.com", "api.jxedt.com", "jiaxiao.jxedt.com", "jxt.jxedt.com",
        "jxtweb.jxedt.com", "m.jxedt.com", "mnks.jxedt.com", "user.jxedt.com", "zgzks.jxedt.com",
        "img.58cdn.com.cn", "j1.58cdn.com.cn", "j2.58cdn.com.cn",
        "jxedt.oss-cn-beijing.aliyuncs.com", "tracklog.58.com", "www.dongchedi.com",
        "apps.apple.com",
        "kaoshiapi.jxedt.com", "hm.baidu.com",
    )
    gate = staticmethod(validate_jiaxiao_yidiantong)
