"""
TaskBot - A Simple File-Based Assistant
---------------------------------------
This agent learns how to remember things by reading and 
writing to a simple text file. 
"""

import os

# The file where the agent will save its memory
MEMORY_FILE = "agent_memory.txt"

def read_tasks():
    """Reads tasks from the text file."""
    # Check if the file exists first
    if not os.path.exists(MEMORY_FILE):
        return []
    
    # Open the file and read the lines
    with open(MEMORY_FILE, "r") as file:
        tasks = file.readlines()
    
    # Clean up the hidden newline characters (\n)
    return [task.strip() for task in tasks]

def add_task(new_task):
    """Saves a new task to the text file."""
    # "a" stands for append, which adds to the end of the file
    with open(MEMORY_FILE, "a") as file:
        file.write(new_task + "\n")

def clear_tasks():
    """Deletes everything in the text file."""
    # "w" stands for write. Opening a file in "w" mode overwrites it completely.
    with open(MEMORY_FILE, "w") as file:
        pass # Doing nothing here just creates an empty file

def run_bot():
    print("======================================")
    print("      📝 TaskBot Assistant 📝       ")
    print("======================================")
    print("Commands you can use:")
    print("- 'add [your task]' to remember something.")
    print("- 'view' to see all your saved tasks.")
    print("- 'clear' to erase memory.")
    print("- 'exit' to say goodbye.\n")

    while True:
        command = input("You: ").strip().lower()

        if command in ["exit", "quit", "bye"]:
            print("TaskBot: Goodbye! See you next time.")
            break

        elif command == "view":
            tasks = read_tasks()
            if len(tasks) == 0:
                print("TaskBot: Your to-do list is completely empty!")
            else:
                print("TaskBot: Here is what you asked me to remember:")
                for index, task in enumerate(tasks):
                    # Adds a number before each task (e.g., 1. Buy milk)
                    print(f"  {index + 1}. {task}")

        elif command.startswith("add "):
            # Cut off the first 4 characters ("add ") to get the actual task
            task_to_add = command[4:].strip()
            if task_to_add:
                add_task(task_to_add)
                print(f"TaskBot: Got it! I have saved '{task_to_add}' to my memory.")
            else:
                print("TaskBot: You need to tell me what to add! (e.g., 'add read a book')")

        elif command == "clear":
            clear_tasks()
            print("TaskBot: Memory wiped. All tasks have been deleted.")

        else:
            print("TaskBot: I'm just a simple bot. Try typing 'view', 'clear', or 'add [task]'.")

# This ensures the bot only runs if you run this script directly
if __name__ == "__main__":
    run_bot()