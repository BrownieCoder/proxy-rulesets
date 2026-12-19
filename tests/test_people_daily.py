"""PeopleDaily exact public entry regressions."""

import public_app_contract as contract

from validate import validate_people_daily


class PeopleDailyContract(contract.PublicAppContract):
    hosts = ("www.peopleapp.com",)
    provider = "PeopleDaily"
    target = "📰 人民日报"
    controls = (
        "app.peopleapp.com", "cdnpeoplefront.aikan.pdnews.cn", "cdnjdphoto.aikan.pdnews.cn",
        "sj.qq.com", "apps.apple.com", "www.people.com.cn",
        "www.news.cn", "www.cctv.com", "peopleapp.com",
        "g.alicdn.com", "wkbrs1.tingyun.com", "hm.baidu.com",
    )
    gate = staticmethod(validate_people_daily)
