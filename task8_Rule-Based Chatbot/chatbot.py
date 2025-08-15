# chatbot.py
# Author: Uday
# Task 8 - Rule-Based Chatbot using if-else

from datetime import datetime

def chatbot():
    print("🤖 Hello! I’m ChatBot. Type 'bye' anytime to exit.\n")
    
    while True:
        user_input = input("You: ").strip().lower()

        # Exit condition
        if user_input in ["bye", "exit", "quit"]:
            print("ChatBot: Goodbye! Have a great day! 👋")
            break

        # Greetings
        if user_input in ["hi", "hello", "hey"]:
            print("ChatBot: Hello! How can I help you today?")
        
        # Personal info
        elif "your name" in user_input:
            print("ChatBot: I’m ChatBot, your friendly assistant.")
        elif "how are you" in user_input:
            print("ChatBot: I’m doing great, thank you! How about you?")

        # Date and Time
        elif "time" in user_input:
            now = datetime.now()
            print("ChatBot: Current time is", now.strftime("%H:%M:%S"))
        elif "date" in user_input:
            today = datetime.now()
            print("ChatBot: Today's date is", today.strftime("%Y-%m-%d"))

        # Weather & Jokes
        elif "weather" in user_input:
            print("ChatBot: I can’t check live weather now, but it’s always sunny in my world!")
        elif "joke" in user_input:
            print("ChatBot: Why did the computer go to the doctor? Because it caught a virus! 😂")

        # Specials
        elif "special" in user_input:
            print("ChatBot: Today's special is coding and coffee! ☕💻")

        # Indian History & Facts
        elif "india" in user_input and "independence" in user_input:
            print("ChatBot: India got independence on 15th August 1947.")
        elif "capital of india" in user_input:
            print("ChatBot: The capital of India is New Delhi.")
        elif "prime minister of india" in user_input:
            print("ChatBot: The current Prime Minister of India is Narendra Modi.")
        elif "national animal" in user_input:
            print("ChatBot: The national animal of India is the Bengal Tiger.")
        elif "national bird" in user_input:
            print("ChatBot: The national bird of India is the Indian Peacock.")

        # Festivals in India
        elif "festivals" in user_input:
            print("ChatBot: Major festivals in India include Diwali, Holi, Eid, Christmas, Pongal, and Onam.")
        elif "diwali" in user_input:
            print("ChatBot: Diwali is the festival of lights, celebrated with diyas, sweets, and fireworks.")
        elif "holi" in user_input:
            print("ChatBot: Holi is the festival of colors, marking the arrival of spring.")

        # General Knowledge
        elif "capital of france" in user_input:
            print("ChatBot: The capital of France is Paris.")
        elif "largest planet" in user_input:
            print("ChatBot: The largest planet in our solar system is Jupiter.")
        elif "fastest animal" in user_input:
            print("ChatBot: The fastest land animal is the cheetah.")
        elif "tallest mountain" in user_input:
            print("ChatBot: Mount Everest is the tallest mountain in the world.")
        elif "largest ocean" in user_input:
            print("ChatBot: The Pacific Ocean is the largest ocean on Earth.")

        # Logical / Fun Questions
        elif "even or odd" in user_input:
            try:
                number = int(user_input.split()[-1])
                if number % 2 == 0:
                    print(f"ChatBot: {number} is Even.")
                else:
                    print(f"ChatBot: {number} is Odd.")
            except:
                print("ChatBot: Please provide a number, e.g., 'even or odd 7'.")
        elif "sum" in user_input or "add" in user_input:
            try:
                numbers = [int(n) for n in user_input.split() if n.isdigit()]
                if len(numbers) >= 2:
                    print(f"ChatBot: The sum is {sum(numbers)}.")
                else:
                    print("ChatBot: Please provide at least two numbers.")
            except:
                print("ChatBot: Please provide valid numbers.")

        elif "riddle" in user_input:
            print("ChatBot: I speak without a mouth and hear without ears. What am I? (Answer: An Echo)")

        # Fun facts
        elif "fun fact" in user_input:
            print("ChatBot: Did you know? Honey never spoils. Archaeologists have found 3000-year-old honey that's still edible!")

        # Default response
        else:
            print("ChatBot: Sorry, I don’t understand. Can you rephrase?")

if __name__ == "__main__":
    chatbot()
