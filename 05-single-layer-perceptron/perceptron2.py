import numpy as np


def unit_step_func(x):
    return np.where(x > 0, 1, 0)

def sigmoid(x):
    return 1 / (1+np.exp(-x))

class Perceptron:

    def __init__(self, learning_rate=0.1, n_iters=30):
        self.lr = learning_rate
        self.n_iters = n_iters
        self.activation_func = sigmoid
        self.weights = None
        self.bias = None

    def fit(self, X, y, feature_names=None):
        n_samples, n_features = X.shape

        self.weights = np.zeros(n_features)
        self.bias = 0

        y_ = np.where(y > 0, 1, 0)

        #Train
        for epoch in range(self.n_iters):

            correct = 0
            show_details = epoch < 4  or epoch == self.n_iters - 1

            if show_details:
                print(f"\n" + "=" * 50)
                print(f"                 START EPOCH {epoch + 1}          ")
                print(f"" + "=" * 50)

            for idx, x_i in enumerate(X):

                linear_output = np.dot(x_i, self.weights) + self.bias

                y_predicted = self.activation_func(linear_output)

                if round(y_predicted) == y_[idx]:
                    correct += 1

                error = y_[idx] - y_predicted
                update = self.lr * (0 if abs(error) < 0.25 else error)

                self.weights += update * x_i
                self.bias += update

                if show_details:
                    animal_type = "Cat" if y_[idx] == 1 else "Dog"
                    pred_type = "Cat" if y_predicted >= 0.5 else "Dog"
                    status = "✅ CORRECT" if update == 0 else "⚠️ Correct (Weights Updated)" if animal_type == pred_type else "❌ MISSED (Weights Updated)"

                    
                    print(f"\n[Animal #{idx + 1}] Actual: {animal_type} | Predicted: {pred_type} -> {status} | Certainty: {y_predicted if animal_type == 'Cat' else (1-y_predicted):.2%}")
                    print(f"Features: {x_i}")
                    print(f"Current Weights: {np.round(self.weights, 3)}")
                    print(f"Current Bias   : {self.bias:.3f}")
                    
            print(f"\n>>> Epoch {epoch + 1} Summary - Accuracy: {correct}/{n_samples} ({correct / n_samples:.2%})")
            
            if not show_details and (epoch + 1) % 5 == 0:
                print(f"\n========== Epoch {epoch + 1} Weights ==========")
                if feature_names is not None:
                    for feature, weight in zip(feature_names, self.weights):
                        print(f"{feature:<15}: {weight:.3f}")
                else:
                    print(self.weights)
                print(f"{'Bias':<15}: {self.bias:.3f}")

    def predict(self, X):
        linear_output = np.dot(X, self.weights) + self.bias
        probabilities = self.activation_func(linear_output)
        return np.where(probabilities >= 0.5, 1, 0)

    def predict_probability(self, X):
        linear_output = np.dot(X, self.weights) + self.bias
        return self.activation_func(linear_output)


def accuracy(y_true, y_pred):
    return np.sum(y_true == y_pred) / len(y_true)

import csv

if __name__ == "__main__":

    feature_names = [
        "Whiskers",
        "Fur",
        "Barks",
        "Meows",
        "Pointy Ears",
        "Bites",
        "Leash"
    ]

    raw_rows = []

    with open("cat and dog data.csv", mode="r") as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            raw_rows.append([float(val) for val in row])

    dataset = np.array(raw_rows)
    
    X = dataset[:, :-1]
    y = dataset[:, -1]

    X_train = X[:40]
    y_train = y[:40]

    X_test = X[40:]
    y_test = y[40:]

    p = Perceptron(
        learning_rate=0.1,
        n_iters=30
    )

    p.fit(X_train, y_train, feature_names)

    predictions = p.predict(X_test)

    print("\n" + "=" * 30)
    print(f"Final Test Accuracy: {accuracy(y_test, predictions) * 100:.2f}%")

    print("\n========== Final Learned Weights ==========")
    for feature, weight in zip(feature_names, p.weights):
        print(f"{feature:<15}: {weight:.3f}")
    print(f"{'Bias':<15}: {p.bias:.3f}")

    print("\n========== Test Predictions ==========")
    for features, actual, prediction in zip(X_test, y_test, predictions):
        print(
            f"{features} | "
            f"Actual: {'Cat' if actual else 'Not Cat'} | "
            f"Predicted: {'Cat' if prediction else 'Not Cat'}"
        )


choice = input("\n\nMake your own animal [Y/N]: ").strip().upper()

while True:
    if choice == "Y":
        animal = []
        
        for i in feature_names:
            animal.append(1 if input(f"Does the animal have {i}: ").strip().upper() == "Y" else 0)

        custom_animal_matrix = np.array([animal])
        
        pred_label = "Cat" if p.predict(custom_animal_matrix)[0] == 1 else "Dog"
        
        y_predicted = p.predict_probability(custom_animal_matrix)[0]

        print(f"\n[ Custom Animal | Predicted: {pred_label} | Certainty: {y_predicted if pred_label == 'Cat' else (1-y_predicted):.2%} ]")
    else:
        break

    choice=input("\nWant to try again? [Y/N]: ").strip().upper()
    if choice == "Y":
        continue
    else:   
        break

