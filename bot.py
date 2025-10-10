import os
from telegram.ext import Updater, CommandHandler, MessageHandler, Filters
import requests
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Store your bot token from the .env file
TOKEN = os.getenv("7956987041:AAGf6sAMMZx-zMj356GKfGoaQjMGeLCXwrc")
AUTHORIZED_USERS = ['SirnS', 'user_id_2']  # Replace with real user IDs

# Dummy rewards database (you can replace this with a database)
user_rewards = {}

# External API for offers (replace with your actual CPAlead API URL or similar)
API_URL = 'https://www.cpalead.com/api/offers?id=3303369'

def start(update, context):
    user_id = update.message.from_user.id
    if str(user_id) not in AUTHORIZED_USERS:
        update.message.reply_text("You are not authorized to use this bot.")
        return
    
    update.message.reply_text("Welcome to the Complete2Earn bot! Type /tasks to get started.")

def tasks(update, context):
    user_id = update.message.from_user.id
    if str(user_id) not in AUTHORIZED_USERS:
        update.message.reply_text("You are not authorized to view tasks.")
        return
    
    # Example: Fetch offers from the external API
    response = requests.get(API_URL)
    if response.status_code == 200:
        tasks_data = response.json()  # Assuming the API returns a list of tasks
        task_list = "\n".join([f"Task {i+1}: {task['name']}" for i, task in enumerate(tasks_data['offers'])])
        update.message.reply_text(f"Here are the available tasks:\n\n{task_list}")
    else:
        update.message.reply_text("Failed to fetch tasks. Please try again later.")

def complete_task(update, context):
    user_id = update.message.from_user.id
    if str(user_id) not in AUTHORIZED_USERS:
        update.message.reply_text("You are not authorized to complete tasks.")
        return
    
    # Check if the task is valid
    task_number = context.args[0] if context.args else None
    if not task_number:
        update.message.reply_text("Please provide a task number to complete.")
        return
    
    # Example reward logic (you can replace it with your own reward system)
    reward = 10  # Example reward value
    if user_id not in user_rewards:
        user_rewards[user_id] = 0
    user_rewards[user_id] += reward
    
    update.message.reply_text(f"Task {task_number} completed! You earned {reward} points. Total rewards: {user_rewards[user_id]} points.")

def main():
    updater = Updater(TOKEN, use_context=True)
    dp = updater.dispatcher

    dp.add_handler(CommandHandler("start", start))
    dp.add_handler(CommandHandler("tasks", tasks))
    dp.add_handler(CommandHandler("complete", complete_task, pass_args=True))

    updater.start_polling()
    updater.idle()

if __name__ == '__main__':
    main()
