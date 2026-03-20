import os
os.environ['PYGAME_HIDE_SUPPORT_PROMPT'] = "hide"

from modules.chatbot_assistant import ChatbotAssistant
from modules.gui import GUI

import pyttsx3

if __name__ == '__main__':
    gui = GUI()

    assistant = ChatbotAssistant('src/intents.json')
    assistant.parse_intents()
    assistant.prepare_training_data()
    assistant.train_model(batch_size=8, lr=0.001, epochs=100)
    assistant.save_model('chatbot_model.pth', 'dimensions.json')
    
    engine = pyttsx3.init()

    gui.ai_loaded(assistant, engine)