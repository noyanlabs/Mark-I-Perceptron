# Mark-I-Perceptron
This repository contains a from-scratch, educational implementation of a binary perceptron. It demonstrates how a perceptron's weights change during learning and how a small perceptron can classify simple pixel patterns.

_**I have also trained a 512 × 8 perceptron using 12 images (20 × 20 pixels each), as shown below.**_
![Training Dataset](assets/Training_data.png)

_**I then tested it on the 8 examples shown below, and it successfully classified all of them correctly.**_
![Testing Dataset](assets/Testing_data.png)

This is discussed in detail below.

Let's start from scratch and gradually build on these concepts.

## What is a Neuron and a Perceptron?

In **1943, Warren McCulloch and Walter Pitts** proposed a mathematical model of a neuron based on logic. They suggested that a neuron receives inputs from other neurons and fires when the sum of these inputs exceeds a certain threshold ($\theta$). Otherwise, it remains inactive. This can be mathematically represented as:

$$
y =
\begin{cases}
1 & \text{, } \sum x_i \geq \theta \\
0 & \text{, } \sum x_i < \theta \\
\end{cases}
$$

In **1949 Donal Hebb** proposed that repeated activation between neurons strengthens their connections. In simple terms, _**"Neurons that fire together, wire together".**_
This idea can be mathematically represented as:

$$
\delta w = \eta x y
$$

where,
- $\delta w$ = Change in the connection weight of the neuron x and y.
- $x$, $y$ = The activation of neuron x, y.
- $\eta$ = The proportionality constant, also called learning rate.

In **1957, Frank Rosenblatt** introduced the Perceptron, combining ideas from earlier neural models with a learning mechanism. A perceptron is a simple computational model for making binary decisions. It receives input values, multiplies each input by its corresponding weight, adds the results along with a bias, and then applies a threshold function.

![Neuron](assets/Neuron.png)

So mathematically it is:

$$
y =
\begin{cases}
1 & \text{, } \sum w_i x_i \geq \theta \\
0 & \text{, } \sum w_i x_i < \theta \\
\end{cases}
$$

let's say b = bias, then:

$$
y =
\begin{cases}
1 & \text{, } \sum w_i x_i + b \geq 0 \\
0 & \text{, } \sum w_i x_i + b < 0 \\
\end{cases}
$$

b = $-\theta$


## So what is Mark I Perceptron?

The Mark I Perceptron was a physical machine designed by Frank Rosenblatt in 1957 and completed in 1958. This machine could learn to recognize patterns using a 20 × 20 grid of sensors. These sensors were connected to 512 association units (A-units), and each association unit was connected to 8 response units (R-units). Each connection between an A-unit and an R-unit had a weight that was physically stored and adjusted using motor-driven potentiometers.

Below is an illustrated diagram of the machine.

![Mark I Perceptron](assets/Mark1Perceptron.png)

The weights of the potentiometers could be adjusted, but the connections between the sensory inputs and the association units were fixed. This is because each association unit was responsible for responding to a particular pattern of sensory input.

Since there were 512 A-units connected to 8 R-units, the machine had:

$$512 \times 8 = 4096$$

connection weights.

Additionally, each R-unit had its own threshold, giving us 8 more parameters (biases).

Therefore, the Mark I Perceptron had a total of:

$$4096 + 8 = 4104$$

adjustable parameters.

## What could Mark I Perceptron do?

The Mark I Perceptron could classify linearly separable patterns. For example, it could identify cards with markings at the top, bottom, left, or right.

I have discussed the Mark I Perceptron in detail and also created a software implementation to demonstrate how it works, what kind of data it can classify, and where it fails.

You can explore the complete explanation and implementation in this [Jupyter Notebook](mark_one_perceptron.ipynb)

---

Once you understand how the Mark I Perceptron works, you can move on to using the [Python package](src/), which is a slightly improved version of the original 512 × 8 Perceptron. An example demonstrating how to use the package is provided in the [examples folder](examples/). Specifically, the [basic_image_classification.py](examples/basic_image_classification.py) file demonstrates how to train and test the Perceptron. The training example mentioned earlier is also available in the examples folder.

When I ran the training session, the weights and biases were updated, and the perceptron converged in just 30 iterations, making only 9 mistakes across the 12 training images.

Below is the graph generated when visualization is enabled.

![Graph](assets/Graph.png)

Steps to test this example on your computer:
1. Run the following commands: (Python 3.9 or later is required because I have used the `|` (dictionary union) inside the `perceptron.py`) 
```
git clone https://github.com/noyanlabs/Mark-I-Perceptron/
cd Mark-I-Perceptron

python3 -m venv .venv
```
2. Run the following commands to activate the venv:
```
# macOS / Linux
source .venv/bin/activate

# Windows PowerShell
.venv\Scripts\Activate.ps1
```
3. Run the following commands to install the dependencies:
```
python3 -m pip install --upgrade pip
python3 -m pip install -r requirements.txt
```
4. Run the below command to start the training session on my training & testing data set:
```
python3 examples/basic_image_classification.py
```

If you want to test it on your training and testing data then:

5. Open `Mark-I-Perceptron/examples/training_data`, `Mark-I-Perceptron/examples/testing_data` directories.
6. Add your own training and testing images.
7. Update the `Mark-I-Perceptron/examples/training_data.json`, `Mark-I-Perceptron/examples/testing_data.json`, by associating your image filenames with their desired output labels (the 8-neuron output layer).
8. Run the command below to test it:
```
python3 examples/basic_image_classification.py
```

## Understanding `src/perceptron.py`

If you want to build your own implementation using the examples provided in this repository, you first need to understand how to use [perceptron.py](src/perceptron.py). Inside perceptron.py, there is a function called `run()`.
It takes four required arguments and two optional arguments:

- List of input samples
- List of corresponding expected outputs
- Number of training iterations
- Learning rate
- log=True (optional): Prints the evaluation results for each iteration.
- visualization=True (optional): Generates a graph showing how the weights and biases change over the training iterations.

The function returns the trained model parameters.

To test the trained model on your own data, pass these parameters to the fire_output_layer() function, which returns the activations of the output layer.

The function takes two arguments:

- Input layer containing your testing data.
- Model parameters returned by run().

That's it! You can now use these functions to experiment with perceptrons and build small projects of your own.

Happy learning!

☺️ Thanks for visiting!!

Yours Truly,

Noyan
