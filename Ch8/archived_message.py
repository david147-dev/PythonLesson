def send_messages(messages, sent_messages):
    """Print each message and move it to sent_messages."""
    while messages:
        current_message = messages.pop(0)
        print(f"Sending: {current_message}")
        sent_messages.append(current_message)

messages = ['Hey, how are you?', 'See you at 5!', 'Did you finish the homework?']
sent_messages = []

# Pass a COPY of the list using slice notation [:]
send_messages(messages[:], sent_messages)

print("\nOriginal list:", messages)
print("Sent list:", sent_messages)