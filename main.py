# Import functions from task_manager.task_utils package
from task_manager.task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress, tasks

# Define the main function
def main():
    """
    Main function to run the Task Management System.
    Provides a menu-based interface for users to interact with the system.
    """
    print("=" * 60)
    print("Welcome to the Task Management System!")
    print("=" * 60)
    
    while True:
        print("\n" + "=" * 60)
        print("Task Management System - Main Menu")
        print("=" * 60)
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        print("=" * 60)
        
        choice = input("Enter your choice (1-5): ").strip()

        if choice == "1":
            # Add Task
            print("\n--- Add New Task ---")
            title = input("Enter task title: ").strip()
            description = input("Enter task description: ").strip()
            due_date = input("Enter due date (YYYY-MM-DD format, e.g., 2024-06-26): ").strip()
            
            # Call add_task function which includes validation
            add_task(title, description, due_date)
            
        elif choice == "2":
            # Mark Task as Complete
            print("\n--- Mark Task as Complete ---")
            
            # First, show pending tasks so user knows which index to use
            if not tasks:
                print("No tasks available. Please add a task first.")
            else:
                # Show pending tasks
                view_pending_tasks()
                
                if any(not task["completed"] for task in tasks):
                    try:
                        index_input = input("\nEnter the index of the task to mark as complete: ").strip()
                        index = int(index_input)
                        mark_task_as_complete(index)
                    except ValueError:
                        print("Error: Please enter a valid number for the task index.")
                    except Exception as e:
                        print(f"Error: {str(e)}")
                else:
                    print("No pending tasks to mark as complete.")
                    
        elif choice == "3":
            # View Pending Tasks
            print("\n--- Pending Tasks ---")
            view_pending_tasks()
            
        elif choice == "4":
            # View Progress
            print("\n--- Task Progress ---")
            progress = calculate_progress()
            
            if not tasks:
                print("No tasks available. Progress: 0%")
            else:
                completed_count = sum(1 for task in tasks if task["completed"])
                total_count = len(tasks)
                print(f"Total Tasks: {total_count}")
                print(f"Completed Tasks: {completed_count}")
                print(f"Pending Tasks: {total_count - completed_count}")
                print(f"Progress: {progress:.1f}%")
                
                # Visual progress bar
                bar_length = 30
                filled_length = int(bar_length * progress / 100)
                bar = "█" * filled_length + "░" * (bar_length - filled_length)
                print(f"[{bar}] {progress:.1f}%")
                
        elif choice == "5":
            # Exit
            print("\nThank you for using the Task Management System!")
            print("Exiting the program...")
            break
            
        else:
            print("\nInvalid choice. Please enter a number between 1 and 5.")
        
if __name__ == "__main__":
    main()
