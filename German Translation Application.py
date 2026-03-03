import tkinter as tk
import random
from googletrans import Translator

translator = Translator()

window = tk.Tk()
window.title("English to German Translator")
window.geometry("800x800")

input_label = tk.Label(window, text="Enter the Text", font=("Arial",16))
input_label.pack(pady=10)
input_text = tk.Entry(window, width=50)
input_text.pack(pady=10)

output_label = tk.Label(window, text="Translated Text:",font=("Arial",16))
output_label.pack(pady=10)
output_text = tk.Text(window, height=1, width=38)
output_text.pack(pady=10)

def translate():

    input_text_str = input_text.get()
    output_text_str = translator.translate(input_text_str, src='en', dest='de').text
    output_text.delete(1.0, tk.END)
    output_text.insert(tk.END, output_text_str)

translate_button = tk.Button(window, text="Translate",font=("Arial", 16), command=translate)
translate_button.pack(pady=50)

quizlet_label = tk.Label(window, text="Quizlet Questions",font=("Arial",16))
quizlet_label.pack(pady=10)

questions= [

    {
        "question": "What is the correct translation for 'Telephone'?",
        "answer": "Telefon"
    },
    {
        "question": "How do you say 'Thank You'?",
        "answer": "Danke"
    },
    {
        "question": "What is the correct translation for 'Right'?",
        "answer": "Rechts"
    },
    {
        "question": "How do you say 'Water'?",
        "answer": "Wasser"
    },
    {
        "question": "What is the correct translation for 'Hospital'?",
        "answer": "Krankenhaus",
    }
]

question_label = tk.Label(window, text="", font=("Arial", 12))
question_label.pack(pady=10)

answer_entry = tk.Entry(window, font=("Arial", 12))
answer_entry.pack(pady=10)

correct_label = tk.Label(window, text="Correct answers: 0",font=("Arial",12))
correct_label.pack(pady=10)

incorrect_label = tk.Label(window, text="Incorrect answers: 0",font=("Arial",12))
incorrect_label.pack(pady=10)

def show_next_question():
    answer_entry.delete(0, tk.END)  
    next_question = random.choice(questions)
    question_label.config(text=next_question["question"])

show_next_question()

def check_answer():
    selected_question = question_label.cget("text")
    selected_answer = answer_entry.get().strip()

    for q in questions:
        if q["question"] == selected_question:
            correct_answer = q["answer"]
            break

    if selected_answer == correct_answer:
        correct_label.config(text=f"Correct answers: {int(correct_label.cget('text').split(': ')[1]) + 1}")
    else:
        incorrect_label.config(text=f"Incorrect answers: {int(incorrect_label.cget('text').split(': ')[1]) + 1}")

submit_button = tk.Button(window, text="Submit", font=("Arial", 15), command=check_answer)
submit_button.pack(pady=10)

next_button = tk.Button(window, text="Next", font=("Arial", 15), command=show_next_question)
next_button.pack(pady=10)

show_next_question()

window.mainloop()


