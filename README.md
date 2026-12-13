# Mark-I-Perceptron
The repository contains a from-scratch, educational implementation of a binary perceptron, how its weights change during learning, and how a small perceptron can classify simple pixel patterns.

_**I have also trained the 512 x 8 Perceptron on 12 (20x20 px) images shown below**_
![Training Dataset](assets/Training_data.png)

_**Then I tested it on these 8 examples shown below, and it was able to classify all the examples correctly.**_
![Testing Dataset](assets/Testing_data.png)

This is discussed in detail below.

Let's start from scratch and build on those concepts.

## What is a Neuron?
![Neuron](assets/Neuron.png)

In **1953, Warren McCulloch and Walter Pitts** modeled the neuron using pure math and logic. The proposed that a neuron takes input from other neurons and when the sum of these inputs become greater than a threshold ($\theta$) then the neuron fires, else it doesn't. This could be mathematically modeled as:

$$
y =
\begin{cases}
1 & \text{, } \sum x_i \geq \theta \\
0 & \text{, } \sum x_i < \theta \\
\end{cases}
$$

In **1949 Donal Hebbs** proposed that the repeated firing between two neurons increases the strength of connection between them. In simple words _**Neurons that fire together, wire together.**_
