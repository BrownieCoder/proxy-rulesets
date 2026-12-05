"""Xiachufang exact public entry regressions."""

import public_app_contract as contract

from validate import validate_xiachufang


class XiachufangContract(contract.PublicAppContract):
    hosts = ("www.xiachufang.com",)
    provider = "Xiachufang"
    target = "🍳 下厨房"
    controls = (
        "xiachufang.com", "m.xiachufang.com", "blog.xiachufang.com",
        "i2.chuimg.com", "s.chuimg.com", "sv2.chuimg.com",
        "dup.baidustatic.com", "site.douban.com", "www.douban.com",
        "xiachufang.jobs.feishu.cn",
    )
    gate = staticmethod(validate_xiachufang)
