from models.priority_engine import PriorityEngine

engine = PriorityEngine()

print("=" * 50)
print(" AI MESSAGE NOTIFICATION ROUTER ")
print("=" * 50)

while True:
    message = input("\nEnter Message (type exit to quit): ")

    if message.lower() == "exit":
        break

    result = engine.predict(message)

    print("\nPrediction")
    print("---------------------")
    print("Priority :", result["priority"])
    print("Confidence :", result["score"])
    print("Color :", result["color"])