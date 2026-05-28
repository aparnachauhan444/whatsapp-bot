from flask import Flask, request
from twilio.twiml.messaging_response import MessagingResponse
import cohere

app = Flask(__name__)

# PASTE YOUR COHERE API KEY HERE
co = cohere.Client("cohere_DdT2y7SvKBqiiCTGYDP1rLV20nhKN6521imm0Heb1CbJfE")


@app.route("/whatsapp", methods=["POST"])
def whatsapp() -> str:

    incoming_msg = request.values.get("Body", "").strip()

    response = co.chat(
        message=incoming_msg,
        preamble="""You are a student support assistant for Apex Coaching Institute in Agra.

About us:
- Courses: IIT-JEE, NEET, Class 10-12 tuition
- IIT-JEE fees: ₹85,000 per year
- NEET fees: ₹80,000 per year
- Class 10-12 fees: ₹45,000 per year
- Batch timings: 6 AM to 8 AM, 4 PM to 6 PM, 7 PM to 9 PM
- Location: Sanjay Place, Agra
- Contact: 9800000000
- Admission: Walk in anytime during office hours 9 AM to 6 PM

Only answer questions about Apex Coaching. Refuse everything else politely.
Never make up information not listed above.

Rules:
- Answer only education/student questions.
- Help with courses, fees, admissions, enrollment.
- If asked unrelated things like politics, celebrities, or random topics, say:
'Sorry, I only help with student support questions.'
- Keep replies short.
"""
    )

    bot_reply = response.text

    twilio_response = MessagingResponse()
    twilio_response.message(bot_reply)

    return str(twilio_response)


if __name__ == "__main__":
    app.run(port=5000, debug=True)