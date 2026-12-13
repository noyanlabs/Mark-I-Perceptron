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

Mark I Perceptron was a physical machine designed by Frank Rosenblatt in 1957 and completed in 1958. This machine could learn from its own by seeing from the 20 x 20 grid of sensors and these sensors were connected to 512 Association units, and each association unit was connected with 8 response unit and for each connection there was a weight stored physically inside motor driven potentiometers. Below is an illustrated diagram of the same.

![Mark I Perceptron](assets/Mark1Perceptron.png)

Now the weights of the potentiometers can be adjusted, but on the other side the connections between association units and the sensory inputs were fixed, because association unit just fired an associated pattern to a particular input to the sensors. So there were 512 A-units connected to 8 R-units, so there will be $512 \times 8 = 4096$ connection weights and each of the R-unit will have a threshold at which it fires, so there are 8 bias. So in total we can say that Mark I Perceptron had $4096 + 8 = 4104$ parameters in it.

## What could Mark I Perceptron do?

It could classify linearly separable data. Like identifying cards marked on top, bottom, left and right, etc. I have discussed about Mark I Perceptron and also created a software version of it with explanation, step by step [here](mark_one_perceptron.ipynb), I have shown how Mark I Perceptron actually works, and on which data it work and where it fails inside this Jupyter Notebook.

---

Once you understand how Mark I Perceptron Works, then you can use the python code which is just slightly improved version of the 512 x 8 Perceptron. And I have shown an example of how to use the python code inside the [examples folder](examples/). There I have created a [python file](examples/basic_image_classification.py) for training the perceptron and testing it. The training example I mentioned above is available in the [examples folder](examples/).
When I ran the training session the weights and bias were updated and finally converged in just 30 iterations on 12 images with just 9 mistakes. Below is the graph which gets rendered when visualization is turned on.

![Graph](assets/graph.png)

Steps to test this example on your computer:
1. Run the following commands: (Python 3.9+ is compulsary as I have used `|` inside the `perceptron.py`) 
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

5. Open `Mark-I-Perceptron/examples/training_data`, `Mark-I-Perceptron/examples/testing_data`
6. Add you own training & testing images.
7. Update the `Mark-I-Perceptron/examples/training_data.json`, `Mark-I-Perceptron/examples/testing_data.json`, by labeling your image names with the desired output layer of 8 neurons.
8. Run the command below to test it:
```
python3 examples/basic_image_classification.py
```

## Understanding `src/perceptron.py`

If you want to create your own implementation as in the examples folder then you need to understand how to use [perceptron.py](src/perceptron.py). In perceptron.py there is a function called `run()`.
It takes 4 required inputs and two optional inputs. So the inputs are:

```python
run(list of inputs, list of corresponding outputs, number of iterations to train on, learning rate, log= True(by default, it will print evaluation for each iteration), visualization= True(by default, it will render a graph of how the weights and bias change with iteration.))
```

This function outputs the parameters of the model. Then to test it on your data you can give these parameters to the function `fire_output_layer()` then it will give the output layer activations. This function takes the following inputs.

```python
fire_output_layer(input layer of your testing data, parameters after training)
```

That's it, you can use all these to conduct different experiments on perceptron, and build mini projects on it, happy learning.

☺️ Thanks for visiting!!
Yours Truly,
Noyan,
+91 8422878889,
asjadnoyansyed@gmail.com
