import sounddevice as sd
from PySide6.QtCore import Signal
from PyQt6.QtCore import QThread, pyqtSignal, pyqtSlot, QThread
import numpy as np
import time

# --- Hilo de adquisición de audio en tiempo real ---
class RealTimeAudio(QThread):
    new_audio_data = pyqtSignal(list, name='new serial data')

    def __init__(self, samplerate=44100, blocksize=1024, channels=1, device=2):
        super().__init__()
        self.samplerate = samplerate
        self.blocksize = blocksize
        self.channels = channels
        self.device = 2
        self._running = False

    def run(self):
        self._running = True

        with sd.InputStream(samplerate=self.samplerate, channels=self.channels, blocksize=self.blocksize, device=self.device,dtype='float32') as stream:
            while self._running:
                data, _ = stream.read(self.blocksize)
                self.new_audio_data.emit(data.flatten().tolist())  # Emitir los datos de audio como una lista

    def set_device(self, device):
        self.device = device
        print(f"Dispositivo actualizado: {device}")

    def set_configuration(self, configuration):
        self._running = False

        self.device = configuration['device']
        self.samplerate = configuration['samplerate']

        # print(f"Configuración actualizada: Frecuencia de muestreo: {self.samplerate}, Tamaño de bloque: {self.blocksize}, Canales: {self.channels}")
        # self.start()

        
    def stop(self):
        self._running = False

    
    
