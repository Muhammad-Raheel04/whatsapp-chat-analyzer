import os

import matplotlib.pyplot as plt
import seaborn as sns

OUTPUT_DIR = "../outputs/charts"


def save_chart(filename):
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    plt.tight_layout()
    plt.savefig(os.path.join(OUTPUT_DIR, filename), dpi=300, bbox_inches="tight")

    plt.show()
    plt.close()


def plot_messages_per_person(results):
    data = results["message_stats"]["messages_per_person"]

    plt.figure(figsize=(8, 5))

    ax = sns.barplot(x=data.index, y=data.values)

    plt.title("Message Sent by Each Participant")
    plt.xlabel("Participants")
    plt.ylabel("Number of Messages")
    plt.xticks(rotation=15)

    ax.bar_label(ax.containers[0], padding=3)

    save_chart("messages_per_person.png")


def plot_words_per_person(results):
    data = results["word_stats"]["words_per_person"]

    plt.figure(figsize=(8, 5))
    plt.bar(data.index, data.values)

    plt.title("Words Sent by Each Participant")
    plt.xlabel("Participants")
    plt.ylabel("Total Words")

    save_chart("words_per_person.png")

def plot_average_message_length(results):

    data = results["message_length_stats"]["average_message_length"]

    plt.figure(figsize=(8, 5))
    plt.bar(data.index, data.values)

    plt.title("Average Message Length")
    plt.xlabel("Participants")
    plt.ylabel("Average Characters per Message")

    save_chart("average_message_length.png")
    
def plot_maximum_message_length(results):

    data = results["message_length_stats"]["maximum_message_length"]

    plt.figure(figsize=(8, 5))
    plt.bar(data.index, data.values)

    plt.title("Maximum Message Length")
    plt.xlabel("Participants")
    plt.ylabel("Maximum Characters")

    save_chart("maximum_message_length.png")
    
def plot_messages_per_day(results):

    data = results["activity_stats"]["messages_per_day"]

    plt.figure(figsize=(12, 5))
    plt.plot(data.index, data.values, marker="o")

    plt.title("Daily Messaging Activity")
    plt.xlabel("Date")
    plt.ylabel("Number of Messages")

    plt.xticks(rotation=45)

    save_chart("messages_per_day.png")
    
def plot_messages_per_hour(results):

    data = results["activity_stats"]["messages_per_hour"]

    data = data.reindex(range(24), fill_value=0)

    plt.figure(figsize=(10, 5))
    plt.plot(data.index, data.values, marker="o")

    plt.title("Messaging Activity by Hour")
    plt.xlabel("Hour of Day")
    plt.ylabel("Number of Messages")

    plt.xticks(range(24))

    save_chart("messages_per_hour.png")

def plot_messages_per_weekday(results):

    data = results["activity_stats"]["messages_per_weekday"]

    weekdays = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    # Ensure weekdays appear in calendar order
    data = data.reindex(weekdays, fill_value=0)

    plt.figure(figsize=(10, 5))
    plt.bar(data.index, data.values)

    plt.title("Messaging Activity by Weekday")
    plt.xlabel("Day")
    plt.ylabel("Number of Messages")

    plt.xticks(rotation=30)

    save_chart("messages_per_weekday.png")

def plot_all_results(results):

    plot_messages_per_person(results)
    plot_words_per_person(results)
    plot_average_message_length(results)
    plot_maximum_message_length(results)
    plot_messages_per_day(results)
    plot_messages_per_hour(results)
    plot_messages_per_weekday(results)
