# Smart_Home_Interactive_Demo.ipynb

class Environment:
    """Represents the environment state (time, temperature, presence, light)."""
    
    def _init_(self, name="Environment"):
        self.name = name
        # Default time of day (morning, afternoon, night)
        self.time_of_day = "morning" 
        # Default temperature (hot, cold, comfortable)
        self.temperature = "comfortable" 
        # Default presence (home, away)
        self.presence = "home" 
        # Default natural light level (high, low)
        self.natural_light = "high"
        
    def change_environment_state(self, time, temp, pres, n_light):
        """Updates the environment state based on user input."""
        self.time_of_day = time.lower()
        self.temperature = temp.lower()
        self.presence = pres.lower()
        self.natural_light = n_light.lower()
        # Update the natural light level
        self.update_natural_light_level()

    def update_natural_light_level(self):
        """Include natural light level in environment's state."""
        pass # Placeholder for actual logic if needed, but it uses input directly

    def get_state(self):
        """Returns the current state of the environment."""
        return (self.time_of_day, self.temperature, 
                self.presence, self.natural_light)

    def print_current_state(self):
        """Displays the current environment state."""
        print(f"\n[Environment Status]")
        print(f"Time of Day: {self.time_of_day}")
        print(f"Temperature: {self.temperature}")
        print(f"Presence: {self.presence}")
        print(f"Natural Light: {self.natural_light}")
        

class AI_Agent:
    """Represents the AI Agent (Smart Home Assistant) that makes decisions."""
    
    def _init_(self, name="SmartHomeAssistant"):
        self.name = name
        # Internal state of the agent
        self.lights_on = False
        self.doors_locked = True
        self.heating_on = False
        self.cooling_on = False
        self.thermostat_locked = True

    def get_state(self):
        """Returns the current state of the agent."""
        return (self.lights_on, self.doors_locked, 
                self.heating_on, self.cooling_on, self.thermostat_locked)

    def decide(self, environment):
        """The core decision-making function."""
        
        print("\n[AI Agent Decides]")
        
        time_of_day, temperature, presence, natural_light = environment.get_state()
        
        # 1. Lights decision based on time of day and natural light levels
        if time_of_day in ["evening", "night"]:
            self.lights_on = True
            print("Action: Turning lights ON (It's dark outside).")
        elif natural_light == "low":
            self.lights_on = True
            print("Action: Turning lights ON (Natural light is low).")
        else:
            self.lights_on = False
            # Only print status if we need to explain why they are off
            if natural_light == "high" and time_of_day in ["morning", "afternoon"]:
                print("Status: No need for internal lights if natural light is high.")

        # 2. Thermostat/HVAC decision based on temperature
        if temperature == "hot":
            self.cooling_on = True
            self.heating_on = False
            print("Action: Turning on air conditioning (It's hot).")
        elif temperature == "cold":
            self.heating_on = True
            self.cooling_on = False
            print("Action: Turning on heating (It's cold).")
        else: # comfortable
            self.heating_on = False
            self.cooling_on = False
            print("Status: Thermostat is off (comfortable temperature).")
            
        # 3. Security (Doors) decision based on presence
        if presence == "away":
            self.doors_locked = True
            print("Action: Ensuring doors are LOCKED.")
        elif presence == "home":
            self.doors_locked = False
            print("Status: Doors are UNLOCKED while home.")
            
    def print_current_status(self):
        """Displays the current status of the agent."""
        print(f"\n[Current Status of the Agent ({self.name})]")
        print(f"Lights: {'ON' if self.lights_on else 'OFF'}")
        print(f"Doors: {'LOCKED' if self.doors_locked else 'UNLOCKED'}")
        print(f"Heating: {'ON' if self.heating_on else 'OFF'}")
        print(f"Cooling: {'ON' if self.cooling_on else 'OFF'}")
        print(f"Thermostat Locked: {self.thermostat_locked}")


# --- Interactive Function to simulate the smart home environment and agent ---

def smart_home_simulation():
    """Function to simulate the interaction between environment and AI Agent."""
    
    # Initialize Environment and AI Agent
    env = Environment()
    agent = AI_Agent()
    
    print("\n--- Smart Home Automation System - Interactive Demo ---")
    print("Type 'exit' at any prompt to end the simulation.")
    
    while True:
        # Prompt user to change environment state
        print("\n--- Enter New Environment State (or 'exit') ---")
        
        time_of_day = input("Enter time of day (morning, afternoon, evening, night, or exit): ").lower()
        if time_of_day == 'exit':
            break

        temperature = input("Enter temperature (hot, cold, comfortable): ").lower()
        if temperature == 'exit':
            break

        presence = input("Enter presence (home, away): ").lower()
        if presence == 'exit':
            break

        natural_light = input("Enter natural light level (high, low): ").lower()
        if natural_light == 'exit':
            break

        # 1. Update Environment
        env.change_environment_state(time_of_day, temperature, presence, natural_light)
        env.print_current_state()
        
        # 2. Agent decides based on the new environment state
        agent.decide(env)
        
        # 3. Print final status
        agent.print_current_status()

# --- Start the interactive session ---
if _name_ == "_main_":
    smart_home_simulation()