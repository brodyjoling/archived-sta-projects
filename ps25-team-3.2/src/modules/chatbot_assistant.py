import json
import nltk
import numpy as np
import torch.optim as optim
import os
import random
import torch
import torch.nn as nn

from torch.utils.data import DataLoader, TensorDataset
from modules.chatbot_model import ChatbotModel


class ChatbotAssistant:
    """
    A chatbot assistant for intent recognition and response generation.
    """

    def __init__(self, intents_path, function_mappings=None):
        """
        Initializes the chatbot assistant.

        Args:
            intents_path (str): Path to the intents JSON file.
            function_mappings (dict, optional): A dictionary mapping intents to functions. Defaults to None.
        """
        self.model = None
        self.intents_path = intents_path
        self.documents = []
        self.vocabulary = []
        self.intents = []
        self.intents_responses = {}
        self.function_mappings = function_mappings
        self.X = None
        self.y = None

    @staticmethod
    def tokenize_and_lemmatize(text):
        """
        Tokenizes and lemmatizes the input text.

        Args:
            text (str): Input text.

        Returns:
            list: A list of lemmatized tokens.
        """
        lemmatizer = nltk.WordNetLemmatizer()
        words = nltk.word_tokenize(text)
        return [lemmatizer.lemmatize(word.lower()) for word in words]

    def bag_of_words(self, words):
        """
        Converts a list of words into a bag-of-words vector.

        Args:
            words (list): List of words.

        Returns:
            list: Bag-of-words vector.
        """
        return [1 if word in words else 0 for word in self.vocabulary]

    def parse_intents(self):
        """
        Parses the intents JSON file and prepares training data.
        """
        if os.path.exists(self.intents_path):
            with open(self.intents_path, 'r') as f:
                intents_data = json.load(f)

            for intent in intents_data['intents']:
                if intent['tag'] not in self.intents:
                    self.intents.append(intent['tag'])
                    self.intents_responses[intent['tag']] = intent['responses']

                if 'patterns' in intent:
                    for pattern in intent['patterns']:
                        pattern_words = self.tokenize_and_lemmatize(pattern)
                        self.vocabulary.extend(pattern_words)
                        self.documents.append((pattern_words, intent['tag']))

            self.vocabulary = sorted(set(self.vocabulary))
            self.X, self.y = [], []

            for pattern_words, tag in self.documents:
                bow = self.bag_of_words(pattern_words)
                self.X.append(bow)
                self.y.append(self.intents.index(tag))

    def process_message(self, input_message):
        """
        Predicts the intent of the input message and generates a response.

        Args:
            input_message (str): The user's input message.

        Returns:
            str: The chatbot's response.
        """
        input_words = self.tokenize_and_lemmatize(input_message)
        bag = self.bag_of_words(input_words)
        bag_tensor = torch.tensor([bag], dtype=torch.float32)

        self.model.eval()
        with torch.no_grad():
            predictions = self.model(bag_tensor)
            predicted_class_index = torch.argmax(predictions, dim=1).item()
            confidence = torch.softmax(predictions, dim=1)[0][predicted_class_index].item()

        if confidence >= 0.7:
            predicted_tag = self.intents[predicted_class_index]
            return random.choice(self.intents_responses.get(predicted_tag, []))


        fallbacks = [
            "I don't wanna talk about that83",
            "Can we talk about something else84",
            "This prompt sucks85",
            "Can't you come up with something smarter to say86",
            "I don't feel like talking to you87",
            "Can you stop talking to me88"]
        return random.choice(fallbacks)
        

    def train_model(self, batch_size, lr, epochs):
        """
        Trains the chatbot model using the prepared training data.

        Args:
            batch_size (int): The batch size for training.
            lr (float): The learning rate for the optimizer.
            epochs (int): The number of training epochs.
        """
        self.parse_intents()
        self.model = ChatbotModel(input_size=len(self.X[0]), output_size=len(set(self.y)))

        criterion = nn.CrossEntropyLoss()
        optimizer = optim.Adam(self.model.parameters(), lr=lr)

        self.X_tensor = torch.tensor(self.X, dtype=torch.float32)
        y_tensor = torch.tensor(self.y, dtype=torch.long)

        dataset = TensorDataset(self.X_tensor, y_tensor)
        loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

        for epoch in range(epochs):
            running_loss = 0.0
            for batch_X, batch_y in loader:
                optimizer.zero_grad()
                outputs = self.model(batch_X)
                loss = criterion(outputs, batch_y)
                loss.backward()
                optimizer.step()
                running_loss += loss.item()

    def save_model(self, model_path, dimensions_path):
        """
        Saves the trained model and its dimensions to files.
    
        Args:
            model_path (str): Path to save the model weights.
            dimensions_path (str): Path to save the model dimensions.
        """
        torch.save(self.model.state_dict(), model_path)
        with open(dimensions_path, 'w') as f:
            json.dump({'input_size': self.X_tensor.shape[1], 'output_size': len(self.intents)}, f)


    def load_model(self, model_path, dimensions_path):
        """
        Loads a saved model and its dimensions from files.

        Args:
            model_path (str): Path to the saved model weights.
            dimensions_path (str): Path to the saved model dimensions.
        """
        with open(dimensions_path, 'r') as f:
            dimensions = json.load(f)

        self.model = ChatbotModel(dimensions['input_size'], dimensions['output_size'])
        self.model.load_state_dict(torch.load(model_path))

    def prepare_training_data(self):
        """
        Prepares feature vectors and labels for training.
        """
        self.X, self.y = [], []
        tag_to_index = {tag: idx for idx, tag in enumerate(self.intents)}

        for pattern_words, tag in self.documents:
            bag = self.bag_of_words(pattern_words)
            self.X.append(bag)
            self.y.append(tag_to_index[tag])

        self.X = np.array(self.X)
        self.y = np.array(self.y)
