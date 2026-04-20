import re
import random
import gradio as gr

SYSTEM_STYLE = (
    "You are MiniBuddy AI, a beginner-friendly local assistant. "
    "Be clear, kind, and practical."
)

PROGRAMMING_FACTS = {
    "python": "Python is a beginner-friendly language often used for AI, web development, automation, and data analysis.",
    "java": "Java is an object-oriented language commonly used for backend systems, Android apps, and large software projects.",
    "loop": "A loop repeats code. In Python, common loops are for-loops and while-loops.",
    "function": "A function is a reusable block of code that performs a task. In Python you define one with def.",
    "variable": "A variable stores data, such as text or numbers, so your program can use it later.",
    "list": "A list stores multiple items in order, like [1, 2, 3] or ['apple', 'banana']."
}

def simple_summary(text: str) -> str:
    text = text.strip()
    if not text:
        return "Please enter some text."
    sentences = re.split(r'(?<=[.!?])\s+', text)
    if len(sentences) <= 2:
        return "Summary: " + text
    first = sentences[0].strip()
    second = sentences[1].strip()
    return f"Summary: {first} {second}"

def simple_translate(text: str, direction: str) -> str:
    text = text.strip()
    if not text:
        return "Please enter text to translate."

    dictionary_en_zh = {
        "hello": "你好",
        "python": "Python",
        "study": "学习",
        "summer": "夏天",
        "programming": "编程",
        "skills": "技能",
        "i want to improve my programming skills this summer.": "我想在这个夏天提高我的编程技能。"
    }
    dictionary_zh_en = {
        "你好": "Hello",
        "学习": "study",
        "编程": "programming",
        "技能": "skills",
        "我想在这个夏天提高我的编程技能。": "I want to improve my programming skills this summer."
    }

    if direction == "English to Chinese":
        lower = text.lower()
        return dictionary_en_zh.get(lower, "Local translator demo: I do not know this full sentence yet.")
    else:
        return dictionary_zh_en.get(text, "Local translator demo: I do not know this full sentence yet.")

def generate_plan(goal: str, days: str) -> str:
    goal = goal.strip()
    if not goal:
        return "Please enter a goal."
    try:
        days = int(days)
    except ValueError:
        return "Days must be a number."
    if days <= 0:
        return "Days must be greater than 0."

    plan = []
    for day in range(1, days + 1):
        if day == 1:
            task = f"Learn the basics of {goal}"
        elif day == days:
            task = f"Review everything and build a small project about {goal}"
        else:
            task = f"Practice {goal} with examples and short exercises"
        plan.append(f"Day {day}: {task}")
    return "\n".join(plan)

def answer_question(message: str) -> str:
    msg = message.strip()
    lower = msg.lower()

    if not msg:
        return "Please type a question."

    if any(word in lower for word in ["hello", "hi", "hey"]):
        return "Hello! I am MiniBuddy AI. Ask me about coding, studying, or learning plans."

    for key, value in PROGRAMMING_FACTS.items():
        if key in lower:
            return value

    if "study" in lower or "learn" in lower:
        return "A good study method is: choose one topic, break it into small pieces, practice daily, and review mistakes."

    if "resume" in lower or "internship" in lower:
        return "For an internship project, explain the problem, the tools you used, the features you built, and what you learned."

    if "who are you" in lower:
        return "I am a local lightweight assistant project. I run on your computer and do not need an API key."

    return (
        "I am a lightweight local assistant, so I am not as smart as ChatGPT yet. "
        "But I can still help with basic study questions, summaries, simple translation, and study plans."
    )

def chat_response(message, history):
    return answer_question(message)

with gr.Blocks(title="MiniBuddy AI") as app:
    gr.Markdown("# MiniBuddy AI")
    gr.Markdown("A lightweight local assistant project you can save on your computer. No API key required.")

    with gr.Tab("Chat"):
        gr.ChatInterface(
            fn=chat_response,
            title="MiniBuddy Chat",
            description="Ask about Python, Java, study tips, internships, and basic programming concepts."
        )

    with gr.Tab("Summarizer"):
        summary_input = gr.Textbox(label="Enter text", lines=8, placeholder="Paste a paragraph here...")
        summary_output = gr.Textbox(label="Summary", lines=5)
        summary_button = gr.Button("Summarize")
        summary_button.click(fn=simple_summary, inputs=summary_input, outputs=summary_output)

    with gr.Tab("Translator"):
        translate_input = gr.Textbox(label="Enter text", lines=6)
        translate_direction = gr.Radio(
            choices=["English to Chinese", "Chinese to English"],
            value="English to Chinese",
            label="Direction"
        )
        translate_output = gr.Textbox(label="Translation", lines=6)
        translate_button = gr.Button("Translate")
        translate_button.click(fn=simple_translate, inputs=[translate_input, translate_direction], outputs=translate_output)

    with gr.Tab("Study Plan"):
        goal_input = gr.Textbox(label="Study Goal", placeholder="Example: Python basics")
        days_input = gr.Textbox(label="Days", placeholder="Example: 7")
        plan_output = gr.Textbox(label="Plan", lines=10)
        plan_button = gr.Button("Generate Plan")
        plan_button.click(fn=generate_plan, inputs=[goal_input, days_input], outputs=plan_output)

app.launch()
