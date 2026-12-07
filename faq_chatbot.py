

faq = {
    "timings": "College timings: 9 AM to 4:30 PM.",
    "library": "Library: 9 AM to 5 PM.",
    "wifi": "Wi-Fi: Wi-Fi is in the computer lab, Library.",
    "exam": "Exam: Check the notice board / college website for exam timetable.",
    "fees": "Fees: Please contact the office for fees details.",
    "hostel": "Hostel: Hostel office is open from 9 AM to 5 PM.",
    "canteen": "Canteen: Canteen is near the main ground, open till 4 PM."
}

def get_reply(question):
    question = question.lower()
    for keyword, answer in faq.items():
        if keyword in question:
            return answer
    return "Sorry, please ask the office."

print("Hello! I am the College FAQ Chatbot.")
print("Ask me about timings, library, wifi, exam, fees. Type 'bye' to stop.")

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bot: Goodbye! Have a great day!")
        break
    print("Bot:", get_reply(user))
