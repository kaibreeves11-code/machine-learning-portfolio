**Perceptron Cat Vs. Dog Classifier**

--Overview--

Single layer neural network (perceptron) trained to classify cats and dog based off their traits, featuring an interactive 'create your own animal' mode after training.

--How It Works--

Each feature acts like a fader slider on an audio mixer with cat and dog at opposite ends. The model guesses the animal by combining the animal's present features multiplied by its weights, negative being doglike and positive being catlike, then calculates its certainty by putting the full weighted sum into a sigmoid activation function which returns an answer between 0 and 1, turning the negative vs positive boundary into 0 < dog < 0.5 < cat < 1. 

For example: barks (yes), meows (no), whiskers (yes) = sigmoid(-0.45x1+0.76x0+0.11x1) = sigmoid(-0.34) = 0.42 = dog. 

If the guess is wrong or correct but unsure, all the weights (sliders) of the features the animal possesses move closer to the correct answer (up or down on the audio mixer), based on the value outputted from the sigmoid. The model repeats this many times until it has fit the data set as well as possible. Throughout this process, the model also calculates an extra feature called the bias. If a data set is more cats than dogs, the bias will lean towards cats.

--What I Learned--

- I learned about activation functions, weighted sums and confidence margins.
- I learned the effects of splitting training and test data, The role of the bias in imbalanced data, and the limitations of single-layer networks.

Tutorial Credit: AssemblyAI - https://www.youtube.com/watch?v=aOEoxyA4uXU
