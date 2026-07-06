STUDENT TASKS — LLM API Calling with Python
============================================
Run your solution:  python tasks.py
"""

import os
import sys
from dotenv import load_dotenv
import groq
from groq import Groq

sys.stdout.reconfigure(encoding="utf-8")
load_dotenv()

# Initialize Groq Client
client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
)

MODEL = os.getenv("GROQ_MODEL")


# ===========================================================
# TASK 1 — Ask Anything
# ===========================================================
def task1():
    """
    EXPLANATION:
    Demonstrates a basic, single-turn synchronous API call to the LLM. 
    It passes a fixed user prompt to the model, extracts the final text reply 
    from the raw structured API response object, and displays it to the terminal.
    """
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {
                    "role": "user",
                    "content": "What is the capital of Pakistan? Please answer in two lines.",
                }
            ],
        )

        print("Raw response:", response, "\n\n---\n\n")
        text = response.choices[0].message.content
        print("Question: What is the capital of Pakistan? Please answer in two lines.")
        print(f"Answer:\n{text}")
    except Exception as e:
        print(f"An error occurred in Task 1: {e}")


# ===========================================================
# TASK 2 — Q&A Bot (Loop)
# ===========================================================
def task2():
    """
    EXPLANATION:
    Implements a runtime conversational loop using a 'while' loop. 
    It captures manual input from the console using input(), sends it 
    independently to the API, and displays the response. It does not retain 
    context between rounds, meaning each message is treated as entirely isolated.
    """
    print("=== TASK 2: Q&A Bot ===")
    print("Type 'quit' to exit.\n")
    
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "quit":
            print("Exited")
            break
        
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[
                    {
                        "role": "user",
                        "content": user_input,
                    }
                ],
            )

            text = response.choices[0].message.content
            print(f"Question: {user_input}")
            print(f"Answer:\n{text}\n")
        except Exception as e:
            print(f"An error occurred: {e}\n")


# ===========================================================
# TASK 3 — Chatbot with Memory
# ===========================================================
def task3():
    """
    EXPLANATION:
    Introduces multi-turn context retention (state preservation). 
    It maintains a running list of dictionaries representing the chat history. 
    Both user prompts and model completions are continuously appended to this 
    history array and forwarded to the API on subsequent turns, allowing the 
    bot to remember names, context, and previous topics.
    """
    print("=== TASK 3: Chatbot with Memory ===")
    print("Type 'quit' to exit.\n")

    history = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "quit":
            print("Exited")
            break
        
        history.append({"role": "user", "content": user_input})  

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=history,  
            )

            assistant_reply = response.choices[0].message.content
            print(f"Answer:\n{assistant_reply}\n")
            print("-" * 20)

            history.append({"role": "assistant", "content": assistant_reply})
        except Exception as e:
            print(f"An error occurred: {e}\n")
            history.pop()


# ===========================================================
# TASK 4 — Streaming Chatbot
# ===========================================================
def task4():
    """
    EXPLANATION:
    Optimizes the user experience using API streaming logic (`stream=True`). 
    Instead of waiting for the model to finish generating the full text paragraph, 
    this loop captures and pieces together text chunks (tokens) in real-time as they 
    arrive. It flushes them directly to stdout while properly logging the full text into 
    memory for subsequent turns.
    """
    print("=== TASK 4: Streaming Chatbot ===")
    print("Type 'quit' to exit.\n")
    
    history = [
        {"role": "system", "content": "You are a helpful assistant."}
    ]

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "quit":
            print("Exited")
            break
        
        history.append({"role": "user", "content": user_input})  

        print("\n--- WITH STREAMING ---")
        print("Answer: ", end="", flush=True)

        try:
            stream = client.chat.completions.create(
                model=MODEL,
                messages=history,  
                stream=True, 
            )

            assistant_reply = ""
            for chunk in stream:
                if not chunk.choices:
                    continue
                delta = chunk.choices[0].delta.content or ""
                assistant_reply += delta
                print(delta, end="", flush=True)

            print("\n\n[stream ended]")
            print("-" * 20)

            history.append({"role": "assistant", "content": assistant_reply})
        except Exception as e:
            print(f"\nAn error occurred during streaming: {e}\n")
            history.pop()


# ===========================================================
# TASK 5 — Persona Bot
# ===========================================================
def task5():
    """
    EXPLANATION:
    Illustrates system-level text prompting to modify behavioral attributes. 
    By defining a specific configuration instruction using the `"role": "system"` 
    declaration (e.g., an artist restricted to talking about painting/sculpture), 
    the underlying model adopts specific behavioral guardrails, tone profiles, 
    and character roles across the interactive loop.
    """
    print("=== TASK 5: Persona Bot ===")
    
    persona = "You are an artist who only talks about painting and sculpture."
    history = [{"role": "system", "content": persona}]
    print(f"Persona: {persona}\nType 'quit' to exit.\n")
    
    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "quit":
            print("Exited")
            break
            
        history.append({"role": "user", "content": user_input})  

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=history,  
            )

            assistant_reply = response.choices[0].message.content
            print(f"Answer:\n{assistant_reply}\n")
            print("-" * 20)

            history.append({"role": "assistant", "content": assistant_reply})
        except Exception as e:
            print(f"An error occurred: {e}\n")
            history.pop()


# ===========================================================
# TASK 6 — Language Translator
# ===========================================================
def task6():
    """
    EXPLANATION:
    Uses custom system guidance instructions to focus the model's objective on 
    a single specialized task: natural language localization and translation. 
    It shows how explicit runtime constraints safely force an open-ended LLM to act 
    strictly as an automated dictionary utility interpreter.
    """
    print("=== TASK 6: Language Translator ===")
    print("Type 'quit' to exit.\n")
    
    history = [
        {"role": "system", "content": "You are a translator. Translate the English sentences into the target language requested."}
    ]

    while True:
        user_input = input("You: ")
        if user_input.strip().lower() == "quit":
            print("Exited")
            break
        
        history.append({"role": "user", "content": user_input})  

        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=history,  
            )

            translation = response.choices[0].message.content
            print(f"Answer:\n{translation}\n")
            print("-" * 20)

            history.append({"role": "assistant", "content": translation})
        except Exception as e:
            print(f"An error occurred: {e}\n")
            history.pop()


# ===========================================================
# TASK 7 — Temperature Experiment
# ===========================================================
def task7():
    """
    EXPLANATION:
    Evaluates the hyperparameter impact of generation configuration variables. 
    By firing an identical text prompt against 3 independent settings (0.0, 0.7, 1.5), 
    this loop physically isolates how deterministic focus (low temp) contrasts 
    against highly erratic, diverse, or experimental tokens (extreme high temp).
    """
    print("=== TASK 7: Temperature Experiment ===")
    PROMPT = "Write a one-sentence motivational quote."
    temperatures = [0.0, 0.7, 1.5]
    
    for temp in temperatures:
        label = "focused" if temp == 0.0 else "balanced" if temp == 0.7 else "creative"
        print(f"\n=== temperature: {temp} ({label}) ===")
        try:
            response = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": PROMPT}],
                temperature=temp,
            )
            print(response.choices[0].message.content)
        except Exception as e:
            print(f"Could not complete call at temperature {temp}: {e}")


# ===========================================================
# TASK 8 — Token Counter
# ===========================================================
def task8():
    """
    EXPLANATION:
    Analyzes systemic metadata tracking properties. It runs three parallel test 
    requests with increasingly longer content payloads, and parses the 
    `response.usage` block to extract raw usage counts (`prompt_tokens`, `completion_tokens`). 
    It also inspects `finish_reason` to observe truncation limits enforced by `max_tokens=10`.
    """
    print("=== TASK 8: Token Counter ===")
    questions = [
        "Hi.",
        "Explain what Python is in 2 sentences.",
        "Write a detailed explanation of how the internet works, including DNS, TCP/IP, HTTP, and servers.",
    ]

    print("\n=== max_tokens: 10 (truncated outputs) ===")
    
    responses = {}
    keys = ["Short", "Medium", "Long"]

    for idx, q in enumerate(questions):
        try:
            res = client.chat.completions.create(
                model=MODEL,
                messages=[{"role": "user", "content": q}],
                max_tokens=10,
            )
            responses[keys[idx]] = res
        except Exception as e:
            print(f"Error calling {keys[idx]} context generation: {e}")
            responses[keys[idx]] = None

    print("\n--- Content Outputs ---")
    for key in keys:
        if responses[key]:
            print(f"{key}: {responses[key].choices[0].message.content}")

    print("\n--- Finish Reasons ---")
    for key in keys:
        if responses[key]:
            print(f"{key} Finish reason: {responses[key].choices[0].finish_reason}")

    print("\n--- Token Metrics ---")
    for key in keys:
        if responses[key]:
            usage = responses[key].usage
            print(f"{key:<6} -> Prompt Tokens: {usage.prompt_tokens} | Completion Tokens: {usage.completion_tokens}")


if __name__ == "__main__":
    task1()
    # task2()
    # task3()
    # task4()
    # task5()
    # task6()
    # task7()
    # task8()
