import re

import pandas as pd


def parse_chat(file_path):

    with open(file_path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    pattern = (
        r"^\[(\d{1,2}/\d{1,2}/\d{2,4}), (\d{1,2}:\d{2}:\d{2}\s?[AP]M)\] (.*?): (.*)$"
    )

    messages = []
    current_message = None

    for line in lines:
        line = line.rstrip("\n")

        match = re.match(pattern, line)

        if match:
            if current_message is not None:
                messages.append(current_message)

            date, time, sender, message = match.groups()

            messages.append(
                {"date": date, "time": time, "sender": sender, "message": message}
            )

        else:
            if current_message is not None:
                current_message["message"] += "\n" + line

    if current_message is not None:
        messages.append(current_message)

    return pd.DataFrame(messages)
