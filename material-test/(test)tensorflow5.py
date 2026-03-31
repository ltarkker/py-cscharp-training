import tensorflow as tf

# Carregue o dataset MNIST
mnist = tf.keras.datasets.mnist
(x_train, y_train), (x_test, y_test) = mnist.load_data()

# Normalize os dados
x_train, x_test = x_train / 255.0, x_test / 255.0

# Crie um modelo sequencial
model = tf.keras.Sequential([
    tf.keras.layers.Flatten(input_shape=(28, 28)),
    tf.keras.layers.Dense(128, activation='relu'),
    tf.keras.layers.Dropout(0.2),
    tf.keras.layers.Dense(10, activation='softmax')
])

# Compile o modelo
model.compile(
    optimizer='adam',
    loss='sparse_categorical_crossentropy',
    metrics=['accuracy']
)

# Treine o modelo (use um subset para testes rápidos)
history = model.fit(x_train, y_train, validation_split=0.2, epochs=2)

# Avalie o modelo
loss, accuracy = model.evaluate(x_test, y_test)
print(f"Acurácia no teste: {accuracy:.2f}")