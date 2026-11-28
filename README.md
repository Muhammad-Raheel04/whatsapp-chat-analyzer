# WhatsApp Chat Analyzer 📊

A Python-based data analysis project that extracts, processes, and analyzes WhatsApp conversations to uncover meaningful insights, communication patterns, and activity trends.

The project uses **Python, Pandas, NumPy, Matplotlib, and Seaborn** to transform raw WhatsApp chat exports into structured datasets and visual reports.

## 🎯 Project Overview

Ever wondered what your WhatsApp conversations actually look like when viewed through data?

This project takes an exported WhatsApp `.txt` conversation and applies data analysis techniques to explore communication patterns between two participants.

From message frequency to activity trends, the goal is to turn everyday conversations into meaningful data insights.

## ✨ Features

- **Chat Parsing:** Extracts timestamps, senders, and message content using regular expressions.
- **Multiline Message Support:** Handles messages that span multiple lines.
- **Data Cleaning:** Processes raw chat data and prepares it for analysis.
- **Structured Data:** Converts conversations into Pandas DataFrames.
- **Statistical Analysis:** Analyzes conversation data using Pandas and NumPy.
- **Data Visualization:** Generates charts using Matplotlib and Seaborn.
- **CSV Export:** Saves processed messages for further analysis.

### 📈 Planned Analytics

- Total messages per participant
- Most active days and hours
- Daily and monthly messaging trends
- Word and character frequency
- Emoji usage analysis
- Average message length
- Response time analysis
- Conversation activity patterns

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Pandas | Data manipulation and analysis |
| NumPy | Numerical computations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization |
| Regex | WhatsApp message parsing |

## 📁 Project Structure

```text
whatsapp-chat-analyzer/
│
├── data/
│   ├── raw/
│   │   └── chat.txt
│   │
│   └── processed/
│       └── message.csv
│
├── outputs/
│   └── charts/
│
├── src/
│   ├── main.py
│   ├── parser.py
│   ├── cleaner.py
│   ├── analyzer.py
│   └── visualizer.py
│
├── requirements.txt
└── README.md
```

## ⚙️ Installation & Setup

### 1. Clone the repository

```bash
git clone https://github.com/Muhammad-Raheel04/whatsapp-chat-analyzer.git
```

```bash
cd whatsapp-chat-analyzer
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```powershell
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Export your WhatsApp conversation

1. Open an individual WhatsApp conversation.
2. Select **Export Chat**.
3. Choose **Without Media**.
4. Save the exported `.txt` file.
5. Place it inside:

```text
data/raw/chat.txt
```

### 5. Run the analyzer

Navigate to the source directory:

```bash
cd src
```

Run:

```bash
python main.py
```

The analyzer processes the conversation and generates structured data and visualizations.

## 📊 Output

The project generates:

- Processed conversation data in CSV format.
- Statistical analysis results.
- Visualization charts saved in the `outputs/charts/` directory.

## 🧠 How It Works

The project follows a modular data processing pipeline:

```text
WhatsApp Export (.txt)
         |
         ▼
    Chat Parser
         |
         ▼
    Data Cleaner
         |
         ▼
   Pandas DataFrame
         |
         ▼
   Data Analyzer
         |
         ▼
    Visualizer
         |
         ▼
  Charts & CSV Reports
```

Each module has a separate responsibility, making the project easier to maintain, extend, and test.

## 🚧 Current Development

This project is being developed incrementally.

The current focus is on building a reliable parsing and preprocessing pipeline, followed by statistical analysis and increasingly detailed visualizations.

Future improvements will include deeper text analytics, emoji analysis, response-time calculations, and more advanced conversation insights.

## 🤝 Contributing

Suggestions, improvements, and contributions are welcome!

If you find a bug or have an idea for a new analytical feature, feel free to open an issue or submit a pull request.

## 📜 License

This project is open-source. A license can be added when the repository's licensing terms are decided.

---

**Built with Python 🐍 | Muhammad Raheel**