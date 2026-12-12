def neuron(w, b, x):
    i=0
    w_sum=0
    for activation in x:
        w_sum+=activation*w[i]
        i+=1
    return 1 if w_sum+b>=0 else 0