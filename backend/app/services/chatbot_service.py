import re


def format_chat_response(results):

    answer = ""

    for result in results:

        answer += f"• {result}\n\n"

    return answer.strip()