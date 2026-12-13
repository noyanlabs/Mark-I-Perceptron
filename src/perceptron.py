import copy
from src.neuron import neuron
from src.visualization import visualize


def initialize_parameters():
    return {
        f"w_{i}": [0] * 512
        for i in range(1, 9)
    } | {
        f"b_{i}": 0
        for i in range(1, 9)
    }



def fire_output_layer(input_layer, parameters,  expected_output=None):
    output_layer = [0] * 8
    i = 0
    for activation in output_layer:
        output_layer[i] = neuron(parameters[f"w_{i+1}"], parameters[f"b_{i+1}"], input_layer)
        i += 1
    if expected_output == None:
        return output_layer
    else:
        return output_layer, expected_output, input_layer

def learn(outputs, parameters, learning_rate):
    (ori, exp, inp) = outputs
    for i in range(0, len(ori)):
        if ori[i] != exp[i]:
            for j in range(0, len(parameters[f"w_{i+1}"])):
                parameters[f"w_{i+1}"][j] += (learning_rate * (exp[i] - ori[i]) * inp[j])
            parameters[f"b_{i+1}"] += (learning_rate * (exp[i] - ori[i]))

def run(inputs, expected, iteration, learning_rate, log=True, visualization=True):
    parameters = initialize_parameters()
    if len(inputs) != len(expected):
        raise ValueError("Inputs and expected outputs must have equal lengths.")

    if not inputs:
        raise ValueError("Training data cannot be empty.")

    if any(len(x) != 512 for x in inputs):
        raise ValueError("Every input must contain 512 values.")

    if any(len(y) != 8 for y in expected):
        raise ValueError("Every expected output must contain 8 values.")

    if iteration <= 0:
        raise ValueError("Iteration must be a positive integer.")
    plot_parameters = [copy.deepcopy(parameters)]
    training_mistakes = 0
    if log:
        print("=====================")
        print("|  It  | Evaluation |")
        print("---------------------")
    for i in range(iteration):
        s = fire_output_layer(inputs[i%(len(inputs))],parameters, expected[i%(len(inputs))])
        (ou, ex, inp) = s
        training_mistakes += (1 if ou != ex else 0)
        if log:
            status = "✅" if ou == ex else "❌"
            print(f"| {i+1}  |     {status}     |")
        learn(s, parameters, learning_rate)
        plot_parameters.append(copy.deepcopy(parameters))
    print("=====================\n")
    print(f"❌ Mistakes During Training = {training_mistakes}\n\n")

    if visualization == True:
        visualize(plot_parameters, iteration)

    return parameters