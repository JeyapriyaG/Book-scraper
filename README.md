# Book-scraper
📚 Book Scraper

A lightweight scraper that fetches book details (title, author, price, rating, etc.) from websites and saves them in a structured format. 🚀

✨ Features

🔎 Scrape book titles, authors, prices, ratings

💾 Export data to CSV / JSON

⚡ Fast & reliable scraping with BeautifulSoup / Scrapy

🌐 Easy to extend for multiple websites

🛠 Tech Stack

🐍 Python – Core language

🔎 BeautifulSoup4 – HTML parsing

🌐 Requests – Web requests

📂 Pandas – Data handling & export

🕷 Scrapy (optional) – For large-scale scraping

📦 Installation
# Clone repo
git clone https://github.com/JeyapriyaG/book-scraper.git

cd book-scraper

# Create virtual environment
python -m venv venv

# Activate environment
source venv/bin/activate   # macOS/Linux
venv\Scripts\activate      # Windows

# Install dependencies
pip install -r requirements.txt

🎯 Usage
# Run the scraper
python scraper.py


👉 Output will be saved in:

books.csv 📑

books.json 📑

📸 Example Output
Title	Author	Price	Rating
The Great Gatsby	F. Scott F.	$10.99	⭐⭐⭐⭐☆
To Kill a Mockingbird	Harper Lee	$8.49	⭐⭐⭐⭐⭐
1984	George Orwell	$7.99	⭐⭐⭐⭐☆
📁 Project Structure
book-scraper/
├── scraper.py        # Main scraper script
├── requirements.txt  # Dependencies
├── books.csv         # Output (CSV)
├── books.json        # Output (JSON)
└── README.md         # Documentation

🤝 Contributing

🍴 Fork repo

🌱 Create branch → feature/new-scraper

💡 Commit changes

🚀 Push branch

🔥 Open PR

📝 License

Licensed under MIT – free to use & modify.

🚀 Happy Scraping! 📚✨
