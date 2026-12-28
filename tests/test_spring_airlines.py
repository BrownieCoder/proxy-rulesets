"""SpringAirlines exact public entry regressions."""

import public_app_contract as contract

from validate import validate_spring_airlines


class SpringAirlinesContract(contract.PublicAppContract):
    hosts = ("www.ch.com",)
    provider = "SpringAirlines"
    target = "✈️ 春秋航空"
    controls = (
        "ch.com", "account.ch.com", "ajax.springairlines.com", "appmedia.springairlines.com",
        "ask.ch.com", "b2b.ch.com", "castatic.fengkongcloud.cn", "en.ch.com", "flights.ch.com",
        "gds-openapi.springairlines.com", "help.ch.com", "hk.ch.com", "job.ch.com", "jp.ch.com",
        "kr.ch.com", "media.springairlines.com", "money.ch.com", "news.ch.com", "pages.ch.com",
        "static.geetest.com", "th.ch.com", "trip.ch.com", "apps.apple.com",
        "passport.ch.com", "cms.ch.com", "www.springtour.com",
    )
    gate = staticmethod(validate_spring_airlines)
