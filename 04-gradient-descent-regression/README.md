**Linear Regression From Scratch**

--Overview--

Python script that finds the optimal linear regression for a set of data points using a Mean Squared Error (MSE) loss function.

--How It Works--

The MSE function acts as an error bowl with 3 axes: Error (vertical), slope (m) and y-intercept (b). Starting with m and b at 0, the script calculates the partial derivatives of the bowl with respect to m and b to find which direction slopes downward. It then multiplies those slopes by the learning rate (step size) to take tiny steps toward the bottom of the bowl where the error is the lowest. 

--What I Learned--

- I learned about learning rates, epochs, error functions, derivatives, partial derivatives and gradients.
- I learned how much of an effect the number of epochs and learning rate made on the accuracy of the script.

Tutorial Credit: NeuralNine - https://www.youtube.com/watch?v=VmbA0pi2cRQ
