class OperatorError(Exception):
    status = "ERROR"


class BlockedError(OperatorError):
    status = "BLOCKED"


class UnsupportedError(OperatorError):
    status = "UNSUPPORTED"


class NotRunError(OperatorError):
    status = "NOT_RUN"


class ApprovalRequired(OperatorError):
    status = "APPROVAL_REQUIRED"
