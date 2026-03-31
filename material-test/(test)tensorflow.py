# tests/test_model.py
import pytest
import tensorflow as tf

def test_model_architecture():
    model = tf.keras.Sequential([
        tf.keras.layers.Dense(10, input_shape=(5,))
    ])
    assert len(model.layers) == 1, "O modelo deve ter 1 camada."

def test_data_loading():
    (x_train, y_train), (x_test, y_test) = tf.keras.datasets.mnist.load_data()
    assert x_train.shape == (60000, 28, 28), "Formato incorreto dos dados de treino."

def test_training_loop():
    model = tf.keras.Sequential([tf.keras.layers.Dense(1, input_shape=(1,))])
    model.compile(optimizer='sgd', loss='mse')
    history = model.fit([1, 2, 3], [1, 2, 3], epochs=1, verbose=0)
    assert history.history['loss'][0] < 10, "A perda inicial é muito alta."