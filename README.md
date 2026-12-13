# Mark-I-Perceptron
The repository contains a from-scratch, educational implementation of a binary perceptron, how its weights change during learning, and how a small perceptron can classify simple pixel patterns.

_**I have also trained the 512 x 8 Perceptron on 12 (20x20 px) images shown below**_
![Training Dataset](assets/Training_data.png)

_**Then I tested it on these 8 examples shown below, and it was able to classify all the examples correctly.**_
![Testing Dataset](assets/Testing_data.png)

This is discussed in detail below.

Let's start from scratch and build on those concepts.

## What is a Neuron and a Perceptron?

In **1953, Warren McCulloch and Walter Pitts** modeled the neuron using pure math and logic. They proposed that a neuron takes input from other neurons and when the sum of these inputs become greater than a threshold ($\theta$) then the neuron fires, else it doesn't. This could be mathematically modeled as:

$$
y =
\begin{cases}
1 & \text{, } \sum x_i \geq \theta \\
0 & \text{, } \sum x_i < \theta \\
\end{cases}
$$

In **1949 Donal Hebbs** proposed that the repeated firing between two neurons increases the strength of connection between them. In simple words _**"Neurons that fire together, wire together".**_
This could be mathematically modeled as:

$$
\delta w = \eta x y
$$

where,
- $\delta w$ = Change in the connection weight of the neuron x and y.
- $x$, $y$ = The activation of neuron x, y.
- $\eta$ = The proportionality constant, also called learning rate.

In **1957, Frank Rosenblatt** combined these two theories and proposed the **Mark I Perceptron**. A perceptron is a simple computational model for a binary decision. It receives input values, multiplies each one by a corresponding weight, adds the results and a bias, then applies a threshold.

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

Mark I Perceptron was a physical machine designed by Frank Rosenblatt in 1957 and completed in 1958. This machine could learn from its own by seeing from the 20 x 20 grid of sensors and these sensors were connected to 512 Association units, and each association unit was connected with 8 response unit and for each connection there was a weight stored physically inside potentiometers. Below is an illustrated diagram of the same.

![Mark I Perceptron](assets/Mark1Perceptron.png)
