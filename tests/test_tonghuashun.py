"""Tonghuashun exact public entry regressions."""

import public_app_contract as contract

from validate import validate_tonghuashun


class TonghuashunContract(contract.PublicAppContract):
    hosts = ("m.10jqka.com.cn",)
    provider = "Tonghuashun"
    target = "📈 同花顺"
    controls = (
        "10jqka.com.cn", "www.10jqka.com.cn", "upass.10jqka.com.cn", "vote.10jqka.com.cn",
        "t.10jqka.com.cn", "data.hexin.cn", "i.thsi.cn", "s.thsi.cn",
        "thsf2e-etf-fund-catch.ai.yingfund.com", "ozone.10jqka.com.cn", "stock.10jqka.com.cn",
        "fund.10jqka.com.cn", "goodsfu.10jqka.com.cn", "news.10jqka.com.cn",
        "download.10jqka.com.cn", "job.10jqka.com.cn", "u.thsi.cn",
        "itunes.apple.com", "a.myapp.com", "a.app.qq.com", "comment.10jqka.com.cn", "hm.baidu.com",
    )
    gate = staticmethod(validate_tonghuashun)

    def _assert_store_first_match(self):
        ordered, models = self._current_model()
        self.assertEqual(self._route("itunes.apple.com", ordered, models), ("Apple", "🍎 Apple"))

    def test_store_keeps_apple_provider_and_policy(self):
        self._assert_store_first_match()

    def test_store_detects_an_earlier_direct_override(self):
        marker = "  - RULE-SET,Apple,🍎 Apple\n"
        source = self.read(contract.ROUTES)
        self.assertEqual(source.count(marker), 1)
        # Only change the disposable fixture. Skipping Tonghuashun alone cannot detect this.
        override = "  - DOMAIN,itunes.apple.com,DIRECT\n"
        self.write(contract.ROUTES, source.replace(marker, override + marker))
        ordered, models = self._current_model()
        self.assertEqual(self._route("itunes.apple.com", ordered, models),
                         ("DOMAIN,itunes.apple.com", "DIRECT"))
        with self.assertRaises(AssertionError):
            self._assert_store_first_match()
