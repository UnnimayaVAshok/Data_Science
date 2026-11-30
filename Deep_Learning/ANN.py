"""
ANN - Artificial Neural Networks
------------------------------------

Artificially implementing brain for a machine

used for structured data

worked based on mimicing human brain

structure of neuron

mimicing workflow by passing information betwwen layers

2 types of networks
------------------------

Simple(Single) Layer Neural Nerwork
----------------------------
only 2 layers

1st layer - input layer
2nd layer - output layer


each artificial neuron in input layer is connected with output layer

read dataset by input layer and produce result by output layer

number of artificial neurons in input layer is 
calculated based on the number of input features in the dataset

f(x) = x1w1 + x2w2 + xnwn + activation function

activation function is a mathematical operetion

weight in range between 0 and 1

Multi Layer Neural Networks
-----------------------------
input layer

hidden layers

output layer

performance is high compared to single layer neural network

h1 = x1w11 + x2w21 + x3w31 + x4w41
h2 = x1w12 + x2w22 + x3w32 + x4w42
h3 = x1w13 + x2w23 + x3w33 + x4w43
h4 = x1w14 + x2w24 + x3w34 + x4w44

o/p = h1w1 + h2w2 + h3w3

steps
-------------
1) initialization of neural networks
2) assign weights
3) feed forward propagation
4) backward propagation
5) assign weight

total number of edges = (number of ann) + 1 bias * (next layer ann)
(3+1) * 2 = 8     (2+1)*2 = 6       (2+1)*1 = 3      8 + 6 + 3 = 17//

Activation function
----------------------
1) RELU
2) Sigmoid
3) Softmax
4) tanh

RELU
-------
Rectified Linear Unit

used in hidden layers

f(x) if X >= 0  then x
f(x) if X <  0  then 0

Sigmoid 
-------------

applied in output layer

used in binary classification

1/(1 + e^-x) , ans always between 0 and 1

if ans >= 0.5 then 1 else 0

Softmax
----------
applied in output layer

used in multi classification file

worked based on probability

eg: iris dataset

[0.65 0.81 0.75]
output = 1 (index of highest value)

form a list containing probability of each class and the output will be the index of the list element
having greatest probability

tanh
----------

tanh = (e^x - e^-x)/(e^x + e^-x)

------------------------------------------------------

epochs is the cycle that how many times datasets are passed through the complete network

batch size is the number of records passed at a time..like a batch of 12 records

If output is object then encode it ,its mandatory to done label encoding
reason - activation function or mathematical function

"""