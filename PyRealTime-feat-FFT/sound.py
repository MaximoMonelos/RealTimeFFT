import sounddevice as sd

lista = sd.query_devices(kind='input')

print(lista)

input_devices = [d for d in sd.query_devices() if d['max_input_channels'] > 0]

print(f"Dispositivos de entrada disponibles: {[[d['name'], d['index']] for d in input_devices]}")