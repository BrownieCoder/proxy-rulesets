"""Job51 exact public entry regressions."""

import public_app_contract as contract

from validate import validate_job_51job


class Job51Contract(contract.PublicAppContract):
    hosts = ("www.51job.com",)
    provider = "Job51"
    target = "💼 前程无忧"
    controls = (
        "51job.com", "login.51job.com", "we.51job.com",
        "jobs.51job.com", "ehire.51job.com", "js.51jobcdn.com",
        "fecdn.51jobcdn.com", "imgjl.51jobcdn.com", "www.zhaopin.com",
        "m.51job.com", "xy.51job.com",
    )
    gate = staticmethod(validate_job_51job)
