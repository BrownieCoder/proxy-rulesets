"""GeelyAuto exact public entry regressions."""

import public_app_contract as contract

from validate import validate_geely_auto


class GeelyAutoContract(contract.PublicAppContract):
    hosts = ("www.geely.com",)
    provider = "GeelyAuto"
    target = "🚘 吉利汽车"
    controls = (
        "geely.com", "app.geely.com", "beian.miit.gov.cn", "binyue.geely.com", "boyue.geely.com",
        "dh.geely.com", "dm30webimages.geely.com", "geely-h5.geely.com", "haoyue.geely.com",
        "icon.geely.com", "job.geely.com", "preface.geely.com", "webapi.amap.com", "weibo.com",
        "www.beian.gov.cn", "www.iautocloud.com.cn", "xingyue.geely.com", "xy.geely.com",
        "zgh.com", "geely-app-prod.oss-cn-hangzhou.aliyuncs.com", "apps.apple.com",
        "cpo.geely.com", "ubpdata.geely.com",
    )
    gate = staticmethod(validate_geely_auto)
