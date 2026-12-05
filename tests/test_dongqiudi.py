"""Dongqiudi exact public entry regressions."""

import public_app_contract as contract

from validate import validate_dongqiudi


class DongqiudiContract(contract.PublicAppContract):
    hosts = ("pc.dongqiudi.com",)
    provider = "Dongqiudi"
    target = "⚽ 懂球帝"
    controls = (
        "www.dongqiudi.com", "dongqiudi.com", "m.dongqiudi.com",
        "hao.dongqiudi.com", "sd.qunliao.info", "bdimg7.qunliao.info",
        "img1.qunliao.info", "topic.dongdianqiu.com", "static1.dongdianqiu.com",
        "n.dongdianqiu.com",
        "www.hupu.com",
    )
    gate = staticmethod(validate_dongqiudi)
