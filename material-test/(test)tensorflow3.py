import tensorflow as tf

# Verifique a versão do TensorFlow
print("Versão do TensorFlow:", tf.__version__)

# Teste básico de operação
hello = tf.constant("Hello, TensorFlow!")
print(hello.numpy().decode())  # Saída: "Hello, TensorFlow!"