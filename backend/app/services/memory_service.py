chat_memory = []


def add_message(role, content):

    chat_memory.append({
        "role": role,
        "content": content
    })

    # Keep only last 10 messages
    if len(chat_memory) > 10:
        chat_memory.pop(0)


def get_memory():

    return chat_memory


def clear_memory():

    global chat_memory

    chat_memory = []