import tensorflow as tf

# Defina uma função e verifique seu gradiente
x = tf.Variable(2.0)
with tf.GradientTape() as tape:
    y = x ** 2
dy_dx = tape.gradient(y, x)
assert dy_dx.numpy() == 4.0, "Gradiente incorreto."