import logging


logging.basicConfig(
    filename="activity.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

print("Type your actions. Type 'exit' to stop logging.")

while True:
    action = input("Enter activity: ")

    if action.lower() == "exit":
        print("Logging stopped.")
        break

    logging.info(f"User action: {action}")
    print("Action logged.")
