import os
import logging
from dotenv import load_dotenv
from telegram import Update, InlineKeyboardButton, InlineKeyboardMarkup
from telegram.ext import Application, CommandHandler, CallbackQueryHandler, ContextTypes

# --- Configuration ---
load_dotenv()
BOT_TOKEN = os.getenv("BOT_TOKEN")
if not BOT_TOKEN:
    raise ValueError("No BOT_TOKEN found in environment variables. Please set it.")

# Enable logging
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

# --- Educational Content Data ---
# Content is based on widely known best practices for smart contract development.
EDUCATION_DATA = {
    "gas_optimization": {
        "title": "⛽ Gas Optimization Best Practices",
        "text": (
            "Here are key techniques to reduce gas costs in your smart contracts:\n\n"
            "1. **Use `uint256` instead of smaller types**: While it seems intuitive to use smaller types like `uint8`, the EVM operates on 256-bit words, making `uint256` often more gas-efficient.\n\n"
            "2. **Pack your variables**: The EVM stores data in 32-byte slots. By packing multiple smaller variables into one slot, you can save significant gas. Use `struct` and order variables from smallest to largest.\n\n"
            "3. **Use `immutable` and `constant`**: Variables that never change should be declared as `immutable` or `constant`. This saves gas because they are not stored in storage.\n\n"
            "4. **Enable the Optimizer**: Use the Solidity optimizer in your `hardhat.config.js` or `truffle-config.js`. A good setting is `runs: 200`.\n\n"
            "5. **Avoid redundant operations**: Cache repeated calculations in memory and use `++i` instead of `i++` when possible.\n\n"
            "6. **Use libraries for reusable code**: This can help reduce the overall size of your contracts."
        ),
        "learn_more": "https://docs.soliditylang.org/en/latest/gas-optimization.html"
    },
    "security_practices": {
        "title": "🛡️ Smart Contract Security Best Practices",
        "text": (
            "Securing your smart contracts is paramount. Follow these essential practices:\n\n"
            "1. **Use SafeMath or Solidity 0.8+ built-in checks**: To prevent integer overflows and underflows, use OpenZeppelin's `SafeMath` library or the built-in checks in Solidity 0.8.0 and above.\n\n"
            "2. **Implement Access Control**: Use patterns like `onlyOwner` or OpenZeppelin's `AccessControl` to restrict sensitive functions to authorized users.\n\n"
            "3. **Protect against Re-entrancy**: Always use the Checks-Effects-Interactions pattern. This means performing all checks and state changes before any external calls. Consider using OpenZeppelin's `ReentrancyGuard`.\n\n"
            "4. **Use `require()` for input validation**: Validate all external inputs to prevent unexpected behavior.\n\n"
            "5. **Beware of tx.origin**: Never use `tx.origin` for authorization, as it can be exploited. Use `msg.sender` instead.\n\n"
            "6. **Audit your code**: Always get your smart contracts audited by a professional security firm before deploying to mainnet."
        ),
        "learn_more": "https://consensys.github.io/smart-contract-best-practices/"
    },
    "audit_checklist": {
        "title": "📋 Pre-Audit Checklist",
        "text": (
            "Before sending your contract for a professional audit, review this checklist:\n\n"
            "✅ All tests are passing with 100% coverage.\n"
            "✅ The code is well-commented and documented (e.g., using NatSpec).\n"
            "✅ There are no `TODO` comments left in the code.\n"
            "✅ The contract is deployed on a testnet and thoroughly tested.\n"
            "✅ The `require` statements have descriptive error messages.\n"
            "✅ All external dependencies are reviewed and up-to-date.\n"
            "✅ The project's `README` is complete and up-to-date."
        ),
        "learn_more": "https://github.com/ConsenSys/smart-contract-best-practices"
    }
}

# --- Bot Command Handlers ---

async def start(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /start command and show the main menu."""
    user = update.effective_user
    welcome_message = (
        f"Hello {user.first_name}! 👋\n\n"
        "Welcome to **ContractAudit2Bot**! I provide educational resources on smart contract gas optimization and security best practices.\n\n"
        "Please select a topic from the menu below:"
    )
    keyboard = [
        [InlineKeyboardButton("⛽ Gas Optimization", callback_data="gas_optimization")],
        [InlineKeyboardButton("🛡️ Security Practices", callback_data="security_practices")],
        [InlineKeyboardButton("📋 Pre-Audit Checklist", callback_data="audit_checklist")],
    ]
    reply_markup = InlineKeyboardMarkup(keyboard)
    await update.message.reply_text(welcome_message, reply_markup=reply_markup, parse_mode="Markdown")

async def handle_educational_callback(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle button presses and send the corresponding educational content."""
    query = update.callback_query
    await query.answer()

    topic_key = query.data
    topic_data = EDUCATION_DATA.get(topic_key)

    if topic_data:
        message_text = (
            f"*{topic_data['title']}*\n\n"
            f"{topic_data['text']}\n\n"
            f"📖 *Learn More:* {topic_data['learn_more']}\n\n"
            "To go back to the main menu, click the button below."
        )
        keyboard = [
            [InlineKeyboardButton("🔙 Back to Main Menu", callback_data="back_to_menu")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(message_text, reply_markup=reply_markup, parse_mode="Markdown")
    elif query.data == "back_to_menu":
        # Re-send the start menu (simplified by calling the start function logic)
        user = update.effective_user
        welcome_message = (
            f"Hello {user.first_name}! 👋\n\n"
            "Welcome back to **ContractAudit2Bot**! Select a topic below:"
        )
        keyboard = [
            [InlineKeyboardButton("⛽ Gas Optimization", callback_data="gas_optimization")],
            [InlineKeyboardButton("🛡️ Security Practices", callback_data="security_practices")],
            [InlineKeyboardButton("📋 Pre-Audit Checklist", callback_data="audit_checklist")],
        ]
        reply_markup = InlineKeyboardMarkup(keyboard)
        await query.edit_message_text(welcome_message, reply_markup=reply_markup, parse_mode="Markdown")

async def help_command(update: Update, context: ContextTypes.DEFAULT_TYPE) -> None:
    """Handle the /help command."""
    help_text = (
        "🤖 *ContractAudit2Bot Help*\n\n"
        "I provide educational content on smart contract development best practices.\n\n"
        "Here's how to use me:\n"
        "1. Use the /start command to see the main menu.\n"
        "2. Click on any button to learn about gas optimization, security, or the pre-audit checklist.\n"
        "3. Click 'Back to Main Menu' to choose another topic.\n\n"
        "The information I provide is for educational purposes only and should not replace professional advice."
    )
    await update.message.reply_text(help_text, parse_mode="Markdown")

def main() -> None:
    """Start the bot."""
    application = Application.builder().token(BOT_TOKEN).build()

    application.add_handler(CommandHandler("start", start))
    application.add_handler(CommandHandler("help", help_command))
    application.add_handler(CallbackQueryHandler(handle_educational_callback))

    print("🤖 ContractAudit2Bot is starting...")
    application.run_polling()

if __name__ == "__main__":
    main()
