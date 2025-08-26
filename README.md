# 🍕 Pizza Ordering Bot

A beautiful and interactive pizza ordering chatbot built with Python, OpenAI API, and Streamlit.

## ✨ Features

- **🍕 Pizza Menu System**: Complete menu with 7 different pizza types across 3 categories
- **💰 Smart Pricing**: Automatic price calculation with size multipliers and topping costs
- **📋 Order Management**: Full order tracking with customer details and delivery information
- **🔍 Pizza Search**: Search pizzas by name, description, or category
- **🎯 AI-Powered Assistant**: Intelligent conversation for pizza recommendations and customization
- **📱 Multiple Interfaces**: Web interface (Streamlit) and command-line interface
- **💳 Order Processing**: Complete order workflow from menu browsing to checkout
- **📊 Order Tracking**: Real-time order status and delivery estimates

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher
- OpenAI API key

### Installation

1. **Clone or download this repository**
   ```bash
   git clone <repository-url>
   cd PythonChatbot
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Set up your OpenAI API key**
   
   Create a `.env` file in the project root and add your API key:
   ```
   OPENAI_API_KEY=your_openai_api_key_here
   ```
   
   You can get your API key from [OpenAI's platform](https://platform.openai.com/api-keys).

4. **Run the application**
   ```bash
   streamlit run app.py
   ```

5. **Open your browser**
   
   The application will automatically open in your default browser at `http://localhost:8501`

## 📁 Project Structure

```
PythonChatbot/
├── app.py              # Main Streamlit application
├── chatbot.py          # Chatbot logic and OpenAI integration
├── config.py           # Configuration management
├── requirements.txt    # Python dependencies
└── README.md          # This file
```

## 🎛️ Configuration

You can customize the chatbot behavior by modifying the `.env` file:

```env
OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-3.5-turbo
MAX_TOKENS=1000
TEMPERATURE=0.7
```

### Configuration Options

- **OPENAI_API_KEY**: Your OpenAI API key (required)
- **OPENAI_MODEL**: The GPT model to use (default: gpt-3.5-turbo)
- **MAX_TOKENS**: Maximum tokens in responses (default: 1000)
- **TEMPERATURE**: Controls response creativity (0.0-2.0, default: 0.7)

## 🎯 Usage

1. **Start a Conversation**: Type your message in the chat input at the bottom
2. **Adjust Settings**: Use the sidebar to change model, temperature, and max tokens
3. **View Statistics**: Check conversation metrics in the sidebar
4. **Clear History**: Use the "Clear Conversation" button to start fresh

## 🔧 Customization

### Adding New Models

To add support for new models, modify the model selection in `app.py`:

```python
model = st.selectbox(
    "Choose Model",
    ["gpt-3.5-turbo", "gpt-4", "gpt-4-turbo-preview", "your-new-model"],
    index=0
)
```

### Customizing the Interface

You can customize the appearance by modifying the Streamlit components in `app.py`. The application uses Streamlit's built-in components for a clean, modern interface.

## 🛠️ Troubleshooting

### Common Issues

1. **"Configuration Error: OPENAI_API_KEY is required"**
   - Make sure you've created a `.env` file with your API key
   - Ensure the API key is valid and has sufficient credits

2. **"Authentication error"**
   - Check that your OpenAI API key is correct
   - Verify your OpenAI account has active billing

3. **"Rate limit exceeded"**
   - Wait a moment before sending another message
   - Consider upgrading your OpenAI plan for higher rate limits

### Getting Help

If you encounter any issues:

1. Check the error messages displayed in the application
2. Verify your OpenAI API key and account status
3. Ensure all dependencies are installed correctly

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 🙏 Acknowledgments

- Built with [Streamlit](https://streamlit.io/) for the web interface
- Powered by [OpenAI's GPT models](https://openai.com/)
- Uses [python-dotenv](https://github.com/theskumar/python-dotenv) for configuration management

---

**Happy chatting! 🤖💬** 