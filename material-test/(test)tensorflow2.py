import tensorflow as tf

# Verifique se a GPU está sendo detectada
print("GPUs disponíveis:", tf.config.list_physical_devices('GPU'))

# Saída esperada (se houver GPU compatível):
# [PhysicalDevice(name='/physical_device:GPU:0', device_type='GPU')]