"""NetEaseCloudClassroom exact public entry regressions."""

import public_app_contract as contract

from validate import validate_netease_cloud_classroom


class NetEaseCloudClassroomContract(contract.PublicAppContract):
    hosts = ("study.163.com",)
    provider = "NetEaseCloudClassroom"
    target = "🎓 网易云课堂"
    controls = (
        "163.com", "www.163.com", "mooc.study.163.com", "chat.study.163.com", "ai.youdao.com",
        "edu-cms.nosdn.127.net", "edu-image.nosdn.127.net", "icon.nosdn.127.net", "s2.stu.126.net",
        "s.stu.126.net", "mc.stu.126.net", "itunes.apple.com", "weibo.com", "www.icourse163.org",
        "open.163.com", "music.163.com", "you.163.com", "apps.apple.com",
        "course.study.163.com", "zc.reg.163.com", "zz.bdstatic.com", "push.zhanzhang.baidu.com",
    )
    gate = staticmethod(validate_netease_cloud_classroom)
