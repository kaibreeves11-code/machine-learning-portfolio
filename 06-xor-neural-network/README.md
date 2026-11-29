**XOR Two-Layer Neural Network**

--Overview--

A two-layer neural network that takes two inputs that act like features, (0,1) and outputs 0 or 1.

XOR Truth Table  
0,0 -> 0  
0,1 -> 1  
1,0 -> 1  
1,1 -> 0

The reason this cannot be solved with a single perceptron is because these grid points cannot be separated by a clean decision boundary.

--How It Works--

To solve this problem, the model uses 3 neurons: two inputs into 2 hidden neurons, into a third neuron (the final layer) which gives the output. The model learns to use one hidden neuron as an OR gate, and one as an AND gate, whose combined outputs give the XOR gate.
The model learns to do this by calculating the error with the starting weights just like the perceptron. However, this model has 3 neurons and they cannot all be updated by the same amount. The model finds which neuron the error came from by multiplying the strength of each weight by the error by its confidence (the sigmoid's derivative). For example, if a neuron was pointing in the correct direction, it would increase, and if it was pointing in the wrong direction strongly, it would decrease significantly. This is a process called backpropagation. The model does this many times until it can separate the coordinate points as best it can.

--What I Learned--

- I learned about the chain rule of calculus, backpropagation, how neural networks are interconnected, and how they separate non-linearly separable datasets.
- I learned why perceptrons fail at complicated tasks.
