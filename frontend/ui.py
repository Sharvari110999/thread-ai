def chat_function(message, history):

    if history is None:
        history = []

    response = answer_meeting_query(
        query=message,
        chat_history=history
    )

    history.append((message, response))

    return history, ""