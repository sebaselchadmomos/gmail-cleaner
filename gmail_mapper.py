def is_starred(message):
    if "STARRED" in message["labelIds"]:
        return True
    else:
        return False

if __name__ == "__main__":
    message_1 = {"labelIds": ["INBOX", "STARRED"]}
    print(is_starred(message_1))