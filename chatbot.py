from flask import Flask, request, jsonify, send_from_directory
from flask import render_template

app = Flask(__name__)

def get_response(user_input):
        user_input = user_input.lower()
        

        if user_input == "bye":
            return "Chatbot: You are perfectly fine! Have a great day!"
          
        elif any(word in user_input for word in ["hello", "hi", "hey"]):
         return "Hello! How can I assist you today?"

    
        elif "how are you" in user_input:
         return "I'm doing great 😊"

        elif "your name" in user_input:
         return "I'm MediGuide - your medical assistant?"
        elif "what can you do" in user_input:
         return "I can help you with symptoms, basic health advice, and guidance."

        elif "unwell" in user_input:
         return "Tell me your symptoms like fever, headache, cough, etc."
        elif "symptom" in user_input:
            return "Chatbot: Can you please describe your symptom in more detail?" 
       
        elif "fever" in user_input:
            return "Chatbot: Do you have any other symptom along with the fever?" 
        elif "weak" in user_input:
               return "Chatbot: How long have you been experiencing the weakness?"
        elif "cough" in user_input or "sore throat" in user_input:
               return "Chatbot: How long have you been experiencing the cough?"
        elif "headache" in user_input:
               return "Chatbot: Do you have any other symptoms along with the headache?"
        elif "stomach" in user_input:
               return "Chatbot: Are you experiencing any nausea or vomiting along with the stomach pain?" 
        elif "pain" in user_input:
               return "Chatbot: Can you please specify the location of the pain?" 
        elif "joints" in user_input:
               return "Chatbot:Are you experiencing any swelling in your joints along with the pain?"
        
                
        elif "treatment" in user_input:
            return "Chatbot: I can provide general information about treatments, but please consult a healthcare professional for personalized advice."
        elif "medicine" in user_input:
            return "Chatbot: I can provide general information about medicines, but please consult a healthcare professional for personalized advice."
        elif "doctor" in user_input:
            return "Chatbot: I can help you find a doctor in your area. Can you please provide your location?"
        elif "emergency" in user_input:
            return "Chatbot: If you are experiencing a medical emergency, please call your local emergency number immediately."
        elif "appointment" in user_input:
            return "Chatbot: I can help you schedule an appointment with a healthcare professional. Can you please provide your location and preferred date and time?"
        elif "health" in user_input:
            return "Chatbot: I can provide general information about health and wellness. Do you have any specific questions or concerns?"
        elif "diet plans" in user_input:
            return "Chatbot: I can provide you with a suitable dietary plan. Can you provide me with more information and your specific needs?"
        elif "exercise" in user_input:
            return "Chatbot: I Can provide you with an effective exercise routine"
        elif "stress" in user_input:
            return "Chatbot:I can provide you with some stress management and relaxation techniques."
        elif "sleep" in user_input:
            return "Chatbot: I can provide some ways to improve your sleep quality."
        elif "mental" in user_input:
            return "Chatbot: I can provide you with some mental health resources and support."
        elif "virus" in user_input:
            return "Chatbot: I can provide you with information about common viruses and how to protect yourself from them."
        elif "covid" in user_input:
            return "Chatbot: I can provide you with the latest information and guidelines about COVID-19."
        elif "vaccination" in user_input:
            return "Chatbot: I can provide you with information about COVID-19 vaccination and help you find a vaccination center near you."
        elif "allergy" in user_input:
            return "Chatbot: I can provide you with information about allergies and help you identify potential allergens."
            
        elif "pollen" in user_input:
                return "Chatbot: I can provide you with some tips to manage your pollen allergy symptoms."
        elif "chronic" in user_input:
                return "Chatbot: I can provide you with information about chronic conditions and help you manage your symptoms."
        elif "sneeze" in user_input:
                return "Chatbot: I can provide you with some tips to relieve your sneezing and manage your symptoms."
        elif "watery eyes" in user_input:
                return "Chatbot: I can provide you with some tips to relieve your watery eyes and manage your symptoms."
       
        elif "tired" in user_input:
            return "Chatbot: I can provide you with some tips to boost your energy levels and combat fatigue."
        elif "depression" in user_input:
            return "Chatbot: I can provide you with some resources and support for managing depression."
        elif "anxiety" in user_input:
            return "Chatbot: I can provide you with some resources and support for managing anxiety."
        else:
            return "Chatbot: I'm sorry, I didn't understand that. Can you please rephrase your question?"


@app.route("/")
def home():
    return send_from_directory('.', 'Workshop.html')


# 🔥 SERVE CSS + IMAGES (IMPORTANT)
@app.route("/<path:filename>")
def serve_files(filename):
    return send_from_directory('.', filename)


# CHAT API
@app.route("/chat", methods=["POST"])
def chat():
    data = request.json
    user_input = data.get("message")

    response = get_response(user_input)

    return jsonify({"response": response})


if __name__ == "__main__":
    print("Chatbot running at http://127.0.0.1:5000")
    app.run(debug=True)