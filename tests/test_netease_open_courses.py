"""NetEaseOpenCourses exact public entry regressions."""

import public_app_contract as contract

from validate import validate_netease_open_courses


class NetEaseOpenCoursesContract(contract.PublicAppContract):
    hosts = ("open.163.com",)
    provider = "NetEaseOpenCourses"
    target = "🎥 网易公开课"
    controls = (
        "163.com", "www.163.com", "gb.corp.163.com", "c.open.163.com", "s2.open.163.com",
        "vip.open.163.com", "ugc.open.163.com", "open-image.ws.126.net", "static.ws.126.net",
        "m.open.163.com", "so.open.163.com", "v.163.com", "yuedu.163.com", "cidian.youdao.com",
        "fanyi.youdao.com", "www.xuetangx.com", "www.zhihu.com", "study.163.com", "music.163.com",
        "you.163.com", "apps.apple.com",
        "zc.reg.163.com", "urswebzj.nosdn.127.net", "cms-bucket.ws.126.net",
    )
    gate = staticmethod(validate_netease_open_courses)
