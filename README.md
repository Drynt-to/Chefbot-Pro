# 🤖 Chefbot Pro

Your AI-Powered Smart Cooking Assistant

## 🌟 Features

- **AI-Powered Recipes**: Generate automatic recipes with step-by-step instructions and beautiful cooking illustrations
- **Vision Evaluation**: Upload food photos and get AI evaluation with detailed feedback
- **Smart Shopping**: Direct ingredient purchase links to Tokopedia and Shopee
- **Recipe Library**: Access your history, favorites, and cooking achievements

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- pip (Python package installer)

### Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd Chefbot
   ```

2. **Create and activate virtual environment**
   ```bash
   # Windows
   python -m venv venv
   venv\Scripts\activate

   # macOS/Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   # Copy the example file
   cp .env.example .env
   
   # Edit .env and add your API keys
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 📁 Project Structure

```
Chefbot/
├── app.py                 # Main Streamlit application
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore            # Git ignore file
├── README.md             # Project documentation
├── pages/                # Streamlit pages (multipage app)
├── assets/               # Images, icons, static files
├── data/                 # Recipe and user data storage
├── utils/                # Helper functions and utilities
└── config/               # Additional configuration files
```

## 🔑 API Keys

You'll need to obtain API keys from:

- **OpenAI**: [https://platform.openai.com/api-keys](https://platform.openai.com/api-keys)
- **Google Gemini**: [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

Add these keys to your `.env` file.

## 🛠️ Development

### Adding New Features

1. Create new pages in the `pages/` directory
2. Add utility functions in `utils/`
3. Store data in the `data/` directory
4. Update configuration in `config.py`

### Running Tests

```bash
# Add your test commands here
pytest tests/
```

## 📝 License

© 2025 Chefbot Pro. All rights reserved.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 💬 Support

For support, please open an issue in the repository.

---

Made with ❤️ for food lovers
