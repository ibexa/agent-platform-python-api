from enum import StrEnum


class ExecutionErrorCode(StrEnum):
    BAD_REQUEST = "bad_request"
    FORBIDDEN = "forbidden"
    INSUFFICIENT_CREDITS = "insufficient_credits"
    INTERNAL_ERROR = "internal_error"
    LOCKED = "locked"
    MCP_ERROR = "mcp_error"
    MODEL_ERROR = "model_error"
    NOT_FOUND = "not_found"
    PROVIDER_QUOTA_EXCEEDED = "provider_quota_exceeded"
    PROVIDER_RATE_LIMITED = "provider_rate_limited"
    RECURSION_LIMIT = "recursion_limit"
    TIMEOUT = "timeout"
    WORKER_LOST = "worker_lost"

    def __str__(self) -> str:
        return str(self.value)
