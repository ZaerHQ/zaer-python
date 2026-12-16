from enum import StrEnum

class WebhookEvent(StrEnum):
    EXPORT_READY = "export.ready"
    ISSUE_STATUS_CHANGED = "issue.status_changed"
    LIVE_ALERT_OPENED = "live.alert_opened"
    LIVE_ISSUE_NEW = "live.issue_new"
    LIVE_WEEKLY_SUMMARY_READY = "live.weekly_summary_ready"
    PICTURE_CHECK_FINISHED = "picture_check.finished"
    RUN_FAILED = "run.failed"
    RUN_FINISHED = "run.finished"
    RUN_MONEY_RETURNED = "run.money_returned"
    RUN_STARTED = "run.started"
    RUN_VISITOR_FINISHED = "run.visitor_finished"

    def __str__(self) -> str:
        return str(self.value)

    @classmethod
    def _missing_(cls, value: object) -> "WebhookEvent":
        # The API may add a value later (its contract allows it): an unknown one is kept as a plain value.
        member = str.__new__(cls, str(value))
        member._name_ = str(value).upper()
        member._value_ = str(value)
        return member
