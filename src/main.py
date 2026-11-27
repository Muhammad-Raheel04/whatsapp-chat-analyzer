from analyzer import analyze_chat
from cleaner import clean_chat
from parser import parse_chat

df = parse_chat("../data/raw/chat.txt")
df = clean_chat(df)


df.to_csv("../data/processed/message.csv", index=False)

results = analyze_chat(df)



