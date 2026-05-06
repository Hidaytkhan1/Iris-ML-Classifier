import sys


def error_message_detail(error: Exception, error_detail: sys) -> str:
    """Create a developer-friendly error message with file and line details."""
    _, _, exc_tb = error_detail.exc_info()
    file_name = exc_tb.tb_frame.f_code.co_filename if exc_tb else "Unknown file"
    line_number = exc_tb.tb_lineno if exc_tb else "Unknown line"
    return (
        f"Error occurred in python script [{file_name}] "
        f"line number [{line_number}] error message [{str(error)}]"
    )


class CustomException(Exception):
    """Project-level exception wrapper for consistent error reporting."""

    def __init__(self, error_message: Exception, error_detail: sys):
        super().__init__(str(error_message))
        self.error_message = error_message_detail(error_message, error_detail)

    def __str__(self) -> str:
        return self.error_message
