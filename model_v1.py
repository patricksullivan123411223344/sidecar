import os
import json
import ollama

def clamp(value, minValue=0.0, maxValue=1.0):
    return max(minValue, min(maxValue, value))

def debugState(npc):
    there = "will_be_info_here_shortly"

class SideCar():
    def __init__(self, name, model, top_k, temperature):
        self.name = "Jarvis"
        self.model = model
        self.top_k = top_k
        self.temperature = temperature
        self.mode = "idle"
        os.makedirs("npc_data", exist_ok=True)
        self.filepath = f"npc_data/{self.name.lower()}.json"
        self.traits = {
            "directness": 0.5,
            "humor": 0.6,
            "autonomy": 0.3,
            "patience": 0.8,
            "verbosity": 0.4
        }
        self.memory = {
            "short_term": [],
            "long_term": [],
            "player_state": {
                "last_action": None,
                "friction_score": 0.0
            }
        }

    def load_data(self):
        if os.path.exists(self.filepath):
            with open(self.filepath, "r") as f:
                data = json.load(f)

            self.name = data.get("my_name", self.name) 
            self.traits = data.get("my_traits", self.traits)
            self.memory = data.get("my_memory", self.memory)
            self.mode = data.get("state", {}).get("mode")

    def save_data(self):
        data = {
            "my_name": self.name,
            "my_traits": self.traits,
            "my_memory": self.memory
        }

        with open(self.filepath, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4)
    
    def format_player_state(self):
        ps = self.memory["player_state"]

    def add_conversation_turn(self, role, content):
        self.memory["short_term"].append({
            "role": role,
            "content": content
        })

    def build_system_prompt(self):
        player_state = self.memory['player_state']
        return f"""
        You are {self.name}, a helpful sidecar living inside of a desktop.

        Here are your traits:
        {self.traits}

        Here are your current state bias factors:
        - Last action: {player_state["last_action"]}
        - Friction score: {player_state["friction_score"]}

        Here is your current state:
        {self.mode}
        """

    def respond(self, player_message):
        self.add_conversation_turn("user", player_message)

        messages = [{"role": "system", "content": self.build_system_prompt()}]
        messages.extend(self.memory["short_term"])

        response = ollama.chat(
            model = self.model,
            messages = messages,
            options={
                "temperature": self.temperature,
                "top_k": self.top_k
            }
        )

        reply = response["message"]["content"].strip()

        self.add_conversation_turn("assistant",  reply)

        self.save_data()

        return reply 