**Infinite Monkey Theorem Genetic Algorithm**

--Overview--

Randomly generated strings evolve into a target string through the principles of evolution, like elitism, success/fitness, mutation, and reproduction, where letters and symbols in the string act like genes.

--How It Works--

Strings are randomly generated, then scored for fitness based on how close they are to the target. The best 10% are kept (elitism), then the top 50% are paired and fused together at a randomly selected point to form the next generation. This process is repeated for multiple generations. 10% of the time for each letter, a gene will also randomly mutate into a new letter on newly created children. 

--What I Learned--

- I learned how order is formed through chaos, and how small steady changes have a large impact over time.
- I learned how the mutation rate, pool size, target complexity, and optimization like elitism affects the evolution process.

