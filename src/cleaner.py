import pandas as pd


def clean_chat(df):

    df = df.copy()

    df["message"] = df["message"].fillna("").astype(str)
    df["sender"] = df["sender"].fillna("Unkown").astype(str)

    df["message"] = df["message"].str.strip()
    df["sender"] = df["sender"].str.strip()

    df["datetime"] = pd.to_datetime(
        df["date"].astype(str) + " " + df["time"].astype(str),
        format="mixed",
        errors="coerce",
    )

    deleted_patterns = ["this message was deleted", "you deleted this message"]

    df["is_deleted"] = df["message"].str.lower().isin(deleted_patterns)

    media_patterns = [
        "<media omitted>",
        "image omitted",
        "video omitted",
        "audio omitted",
        "sticker omitted",
        "gif omitted",
        "document omitted",
        "(file attached)",
    ]

    df["is_media"] = (
        df["message"]
        .str.lower()
        .apply(lambda msg: any(pattern in msg for pattern in media_patterns))
    )

    df["is_empty"] = df["message"].eq("")

    df["message_type"] = "text"

    df.loc[df["is_media"], "message_type"] = "media"
    df.loc[df["is_deleted"], "message_type"] = "deleted"
    df.loc[df["is_empty"], "message_type"] = "empty"

    df["char_count"] = df["message"].str.len()

    df["word_count"] = df["message"].apply(lambda msg: len(msg.split()))

    return df
