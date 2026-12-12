import matplotlib.pyplot as plt

def visualize(l, iteration):
    x = list(range(iteration + 1))
    for i in range(0, 512):
        for j in range(0, 8):
            plot_w = []
            for k in range(len(l)):
                plot_w += [l[k][f"w_{j + 1}"][i]]
            plt.plot(x, plot_w, color='blue', label='weight')

    for j in range(0, 8):
        plot_b = []
        for k in range(len(l)):
            plot_b += [l[k][f"b_{j + 1}"]]
        plt.plot(x, plot_b, color='red', label='weight')

    plt.show()