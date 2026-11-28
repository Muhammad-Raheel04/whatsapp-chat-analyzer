from analyzer import analyze_chat
from cleaner import clean_chat
from parser import parse_chat
from visualizer import plot_all_results

df = parse_chat("../data/raw/chat.txt")
df = clean_chat(df)


df.to_csv("../data/processed/message.csv", index=False)

results = analyze_chat(df)
plot_all_results(results)
