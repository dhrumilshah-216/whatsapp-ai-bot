# WhatsApp AI Bot 🤖💬

An automated WhatsApp Web bot that uses AI to intelligently respond to messages when you're away. The bot monitors your chat conversations and generates contextual responses using AI when someone else sends you a message.

## ⚡ Features

- **Smart Detection**: Only responds when the latest message is NOT from you
- **AI-Powered Responses**: Uses OpenRouter API for intelligent, contextual replies
- **Automated UI Interaction**: Seamlessly interacts with WhatsApp Web interface
- **Easy Setup**: Simple configuration through environment variables
- **Real-time Monitoring**: Continuously monitors chat for new messages

## 🛠️ Requirements

- Python 3.7+
- WhatsApp Web open in your browser
- OpenRouter API key (or compatible AI service)
- Required Python packages (see requirements.txt)

## 📦 Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/dhrumilshah-216/whatsapp-ai-bot
   cd whatsapp-ai-bot
   ```
  
2. **Create virtual environment**
   ```bash
   python -m venv .venv
   source .venv/bin/activate  # On Windows: .venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Setup environment variables**
   Create a `.env` file in the project root:
   ```env
   OPENAI_API_KEY=your_openrouter_api_key_here
   MODEL=gpt-3.5-turbo
   url=https://openrouter.ai/api/v1/chat/completions
   prompt=You are a helpful AI assistant responding to WhatsApp messages. Keep responses natural and conversational.
   ```

## 🎯 Setup Instructions

### 1. Configure Your System

**Important**: The bot uses screen coordinates to interact with WhatsApp Web. These coordinates are system-specific and may need adjustment.

1. **Open WhatsApp Web** in your browser and position it consistently
2. **Run the cursor utility** to find coordinates for your setup:
   ```bash
   python get_cursor.py
   ```
3. **Update coordinates in `main.py`** if needed:
   ```python
   pyautogui.click(1372, 1040)   # WhatsApp Web tab
   pyautogui.click(257, 212)     # Search box  
   pyautogui.click(329, 434)     # Click on chat
   pyautogui.click(899, 968)     # Message input
   ```

### 2. Set Your Name

Update your name in `main.py`:
```python
MY_NAME = "Dhrumil Shah"  # Replace with your WhatsApp display name
```

## 🚀 Usage

1. **Open WhatsApp Web** in your browser
2. **Run the bot**:
   ```bash
   python main.py
   ```
3. **Enter the contact name** when prompted
4. **Let the bot monitor** - it will automatically respond when others message you

### Stopping the Bot
Press `Ctrl+C` to safely stop the bot.

## 📁 Project Structure

```
whatsapp-ai-bot/
├── main.py              # Core automation logic
├── ai_talker.py         # AI API communication
├── get_cursor.py        # Utility to find mouse coordinates
├── requirements.txt     # Python dependencies
├── .env                 # Environment variables (create this)
├── .gitignore          # Git ignore file
└── README.md           # This file
```

## 🔧 Configuration

### Environment Variables

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENAI_API_KEY` | Your OpenRouter API key | `sk-or-v1-xxx...` |
| `MODEL` | AI model to use | `gpt-3.5-turbo` |
| `url` | API endpoint URL | `https://openrouter.ai/api/v1/chat/completions` |
| `prompt` | System prompt for AI | `You are a helpful assistant...` |

### Customization Options

- **Response Delay**: Modify `time.sleep(2)` in the main loop
- **AI Token Limit**: Adjust `max_tokens` in `ai_talker.py`
- **Name Matching**: Update `MY_NAME` for accurate sender detection

## ⚠️ Important Notes

### Screen Resolution Dependencies
- Coordinates are specific to your screen resolution and browser layout
- Test thoroughly before leaving unattended
- Consider using multiple coordinate sets for different setups

### WhatsApp Web Requirements
- Keep WhatsApp Web tab active and visible
- Ensure consistent browser zoom level (recommend 100%)
- Stable internet connection required

### Rate Limiting
- The bot includes basic delays to avoid detection
- Monitor for any WhatsApp restrictions on automated behavior
- Consider longer delays between responses for natural conversation flow

## 🐛 Troubleshooting

### Common Issues

**Bot clicks wrong areas:**
- Run `get_cursor.py` to verify coordinates
- Adjust coordinates in `main.py`
- Ensure consistent browser window size

**API errors:**
- Verify `.env` file configuration
- Check API key validity and credits
- Confirm internet connection

**Not responding to messages:**
- Check if `MY_NAME` matches your WhatsApp display name exactly
- Verify regex pattern matches your chat timestamp format
- Ensure chat history is being copied correctly

### Debug Mode
Add print statements in `main.py` to debug:
```python
print(f"Chat history: {chat_history}")
print(f"Should respond: {should_respond(chat_history)}")
```

## 📝 Dependencies

- `pyautogui` - GUI automation
- `pyperclip` - Clipboard operations  
- `requests` - API communication
- `python-dotenv` - Environment variable management

## 🚨 Disclaimer

- This bot automates WhatsApp Web interactions
- Use responsibly and in accordance with WhatsApp's Terms of Service
- Test thoroughly before using in important conversations
- The author is not responsible for any misuse or consequences
- Consider informing contacts that you're using an automated response system

## 🤝 Contributing

Feel free to fork this project and submit pull requests for improvements:
- Better error handling
- Cross-platform coordinate detection
- Multiple chat support
- Enhanced AI prompting

## 📄 License

This project is for educational purposes. Please respect WhatsApp's Terms of Service and use responsibly.

---

**Made with ❤️ for automating WhatsApp conversations**