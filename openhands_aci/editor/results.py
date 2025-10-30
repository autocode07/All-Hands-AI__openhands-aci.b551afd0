from dataclasses import asdict, dataclass, fields

from .config import MAX_RESPONSE_LEN_CHAR
from .prompts import CONTENT_TRUNCATED_NOTICE


@dataclass
class ToolResult:
    """Represents the result of a tool execution."""
    output: str | None = None
    error: str | None = None

    def __bool__(self):
        """TODO: Implement this function"""
        pass

    def to_dict(self, extra_field: (dict | None)=None) ->dict:
        """TODO: Implement this function"""
        pass


@dataclass
class CLIResult(ToolResult):
    """A ToolResult that can be rendered as a CLI output."""

    # Optional fields for file editing commands
    path: str | None = None
    prev_exist: bool = True
    old_content: str | None = None
    new_content: str | None = None


def maybe_truncate(
    content: str, truncate_after: int | None = MAX_RESPONSE_LEN_CHAR
) -> str:
    """
    Truncate content and append a notice if content exceeds the specified length.
    """
    return (
        content
        if not truncate_after or len(content) <= truncate_after
        else content[:truncate_after] + CONTENT_TRUNCATED_NOTICE
    )
