"""
Responder

Converts tool outputs into the final response.
"""

from core.tool_result import ToolResult


class Responder:

    def create_response(
        self,
        result: ToolResult
    ) -> str:

        if not result.success:

            return result.error or "Something went wrong."

        if isinstance(result.output, dict):

            if "answer" in result.output:
                return str(result.output["answer"])

            if "context" in result.output:
                return str(result.output["context"])

        return str(result.output)