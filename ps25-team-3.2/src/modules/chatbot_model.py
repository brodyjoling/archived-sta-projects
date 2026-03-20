import torch.nn as nn

class ChatbotModel(nn.Module):
    """
    A neural network model for intent classification in a chatbot.
    """

    def __init__(self, input_size, output_size):
        """
        Initializes the neural network layers.

        Args:
            input_size (int): The size of the input feature vector.
            output_size (int): The number of output classes (intents).
        """
        super(ChatbotModel, self).__init__()
        self.fc1 = nn.Linear(input_size, 128)
        self.fc2 = nn.Linear(128, 64)
        self.fc3 = nn.Linear(64, output_size)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.5)

    def forward(self, x):
        """
        Defines the forward pass of the neural network.

        Args:
            x (torch.Tensor): Input tensor.

        Returns:
            torch.Tensor: Output tensor with predictions.
        """
        x = self.relu(self.fc1(x))
        x = self.dropout(x)
        x = self.relu(self.fc2(x))
        x = self.dropout(x)
        x = self.fc3(x)
        return x
