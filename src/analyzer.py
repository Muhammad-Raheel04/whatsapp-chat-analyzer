def get_message_stats(df):

    total_messages = len(df)
    messages_per_person = df["sender"].value_counts()

    return {
        "total_messages": total_messages,
        "messages_per_person": messages_per_person,
    }


def get_word_stats(df):

    words_per_person = df.groupby("sender")["word_count"].sum()

    total_words = df["word_count"].sum()

    return {"total_words": total_words, "words_per_person": words_per_person}


def get_message_length_stats(df):

    avg_length = df.groupby("sender")["char_count"].mean()
    max_length = df.groupby("sender")["char_count"].max()

    return {
        "average_message_length": avg_length,
        "maximum_message_length": max_length,
    }


def get_activity_stats(df):

    messages_per_day = df.groupby(df["datetime"].dt.date).size()

    messages_per_hour = df.groupby(df["datetime"].dt.hour).size()

    messages_per_weekday = df.groupby(df["datetime"].dt.day_name()).size()

    return {
        "messages_per_day": messages_per_day,
        "messages_per_hour": messages_per_hour,
        "messages_per_weekday": messages_per_weekday,
    }


def analyze_chat(df):

    return {
        "message_stats": get_message_stats(df),
        "word_stats": get_word_stats(df),
        "message_length_stats": get_message_length_stats(df),
        "activity_stats": get_activity_stats(df),
    }
