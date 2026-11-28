import numpy as np

def sigmoid(x):
    return 1 / (1 + np.exp(-x))

class Neuron:

    def __init__(self, n_features, learning_rate=0.1):
        self.lr = learning_rate
        self.weights = np.random.uniform(-0.5, 0.5, n_features)
        self.bias = np.random.uniform(-0.5, 0.5)

    def predict(self, x_i):
        linear_output = np.dot(x_i, self.weights) + self.bias
        probabilities = self.activation_func(linear_output)
        return np.where(probabilities >= 0.5, 1, 0)

    def forward(self, x_i):
        linear_output = np.dot(x_i, self.weights) + self.bias
        return sigmoid(linear_output)

    def update(self, x_i, error_signal):
        update = self.lr * error_signal
        self.weights += update * x_i
        self.bias += update
        
def accuracy(y_true, y_pred):
    return np.sum(y_true == y_pred) / len(y_true)

training_data = np.array([
    [0,1,1],
    [1,1,0],
    [0,0,0],
    [1,0,1],
    [0,1,1],
    [1,1,0],
    [0,1,1],
    [1,1,0],
    [0,0,0],
    [1,0,1],
    [0,1,1],
    [1,1,0]        
])

X = training_data[:, :-1]
y = training_data[:, -1]


n1 = Neuron(n_features=2, learning_rate=1.0)
n2 = Neuron(n_features=2, learning_rate=1.0)
n3 = Neuron(n_features=2, learning_rate=1.0)

def tuned_error_signal(neuron_output, raw_error): #derivative (simplified from e^-x/(1+e^-x)^2)
    return raw_error * (neuron_output * (1.0 - neuron_output))


n_iters = 5000
for epoch in range(n_iters):
    
    for idx, x_i in enumerate(X):
        #1. Forward pass
        out1 = n1.forward(x_i)
        out2 = n2.forward(x_i)
        hidden_outputs = np.array([out1, out2])
        final_pred = n3.forward(hidden_outputs)

        #2. Error Calculations (Backward pass)
        n3_error = y[idx] - final_pred
        n1_error = n3_error * n3.weights[0]
        n2_error = n3_error * n3.weights[1]

        #3. Change error by sigmoid slope 
        n3_final_error = tuned_error_signal(final_pred, n3_error)
        n1_final_error = tuned_error_signal(out1, n1_error)
        n2_final_error = tuned_error_signal(out2, n2_error)

        #Updates
        n3.update(hidden_outputs, n3_final_error)
        n1.update(x_i, n1_final_error)
        n2.update(x_i, n2_final_error)

#Final Verification
predictions = []
for x_i in X:
    o1 = n1.forward(x_i)
    o2 = n2.forward(x_i)
    h_out = np.array([o1, o2])
    p = 1 if n3.forward(h_out) >= 0.5 else 0
    predictions.append(p)

print("Predictions:", predictions)
print("True Targets:", " ".join([str(int(val)) for val in y]))
print(f"Accuracy: {accuracy(y, np.array(predictions)):.2%}")
