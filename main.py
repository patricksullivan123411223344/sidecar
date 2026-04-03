import ollama 
from model_v1 import SideCar

sidecar = SideCar("Sidecar", "lfm2.5-thinking:1.2b", 60, 0.4)
running = True

print("type quit or exit to end conversation")

while running:
    user_message = input("You: ")
    if user_message.lower() in ["exit", "quit"]:
        print("Model: See you soon!")
        running = False

    response = sidecar.respond(user_message)

    assistant_message = response

    print(f"Sidecar: {assistant_message.strip()}")

