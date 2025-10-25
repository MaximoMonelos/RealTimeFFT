import sys
import numpy as np
from scipy.fft import fft
from pyqtgraph.Qt import QtGui, QtCore
from PySide6.QtCore import QRect, Signal
from PySide6.QtWidgets import QMainWindow, QApplication, QPushButton
from PySide6.QtWidgets import QGridLayout, QWidget
from collections import deque
from PyQt6.QtCore import QThread, pyqtSignal, pyqtSlot
import sounddevice as sd

from userconfig import Ui_UserConfig

from SerialThread import SerialReaderThread, list_serial_ports

from RealTimeAudio import RealTimeAudio

import pyqtgraph as pg

#Ventana usuario

class UserConfig(QMainWindow):

    new_settings = Signal(dict, name='new settings')
    start_fft = Signal(name='start fft')

    def __init__(self):
        super().__init__()
        self.setWindowTitle("Configuración de Usuario")

        self.ui = Ui_UserConfig()
        self.ui.setupUi(self)
        input_device = sd.query_devices()
        print(sd.query_devices())
        
        output_devices = [d for d in sd.query_devices() if d['max_output_channels'] > 0]
        input_devices = [d for d in sd.query_devices() if d['max_input_channels'] > 0]
        # print(f"Dispositivos de entrada disponibles: {[d['name'] for d in input_devices]}")

        self.audio_inputs = [[d['name'],d['index']] for d in input_devices]

        self.ui.cbInputDevice.addItems([d['name'] for d in input_devices])
        self.ui.cbOutputDevice.addItems([d['name'] for d in output_devices])
        self.ui.sbSampleRate.setValue(44100)
        self.ui.btnApply.clicked.connect(self.apply_settings)

    def apply_settings(self):
        samplerate = self.ui.sbSampleRate.value()
        device = self.audio_inputs[self.ui.cbInputDevice.currentIndex()][1]
        self.ui.btnApply.setText("Desconectar" if not self.ui.btnApply.text() == "Desconectar" else "Aplicar")
        # print(f"Configuración aplicada: Dispositivo: {device}, Frecuencia de muestreo: {samplerate}")
        self.new_settings.emit({
            'samplerate': samplerate,
            'device': device})
        self.start_fft.emit()  # Emitir señal para iniciar el FFT


class RealTimeFFT(QThread):
    new_fft_data = pyqtSignal(list, name='new_fft_data')

    def __init__(self, blocksize=1024):
        super().__init__()
        self.blocksize = blocksize
        self._running = False

    def process_audio_data(self, data):
        # Perform FFT on the audio data using scipy
        fft_data = fft(data)
        magnitude = np.abs(fft_data[:len(fft_data)//2+1])  # Solo la mitad positiva
        self.new_fft_data.emit(magnitude.tolist())  # Emitir magnitud de la FFT
        # print(f"FFT magnitude: {magnitude}")

    def run(self):
        self._running = True
        while self._running:
            # Simulate receiving audio data
            # data = np.random.rand(self.blocksize)
            # fft_data = fft(data)
            # self.new_fft_data.emit(fft_data.real.tolist())  # Emit real part of FFT as a list
            # print(fft_data.real)
            self.msleep(100)  # Simulate processing delay

    def stop(self):
        self._running = False

# --- Ventana de gráfico ---
class PlotWindow:
    def __init__(self):
        self.win = pg.GraphicsLayoutWidget(show=True)
        self.win.setWindowTitle('PyRealTime')
        self.win.resize(800, 600)
        self.plot = self.win.addPlot(title="FFT en tiempo real")
        self.curve = self.plot.plot()
        self.plot.setLabel('left', 'Valor', units='V')
        self.plot.setLabel('bottom', 'Frecuencia', units='hz')
        self.plot.setXRange(0, 20000, padding = 0)
        self.plot.setYRange(0, 550, padding = 0)
        self.plot.showGrid(x = True, y = True)
        yticks = [(y, str(y)) for y in range(0, 551, 25)]
        self.plot.getAxis('left').setTicks([yticks])
        self.plot.setMouseEnabled(x = False , y = False)
        self.data = deque([0]*100, maxlen=100)  # Usar deque para mantener un tamaño fijo
        self.is_stop = False
        self.ptr = 0
        # self.timer = QtCore.QTimer()
        # self.timer.timeout.connect(self.update)
        # self.timer.start(10)

    def update(self, data: list):
        if self.is_stop:
            return
        # Suponemos que data es la mitad positiva de la FFT (magnitud)
        samplerate = 44100  # Cambia esto si usas otro samplerate
        n = (len(data) - 1) * 2  # n es el tamaño original de la señal
        freqs = np.fft.rfftfreq(n, 1/samplerate)
        magnitude = (np.abs(data) / 1024) * 1.279411765 * 1000
        print(max(magnitude))
        # Ajustar shapes si hay diferencia de 1 elemento
        min_len = min(len(freqs), len(magnitude))
        self.curve.setData(x=freqs[:min_len], y=magnitude[:min_len])
        self.plot.setLabel('bottom', 'Frecuencia', units='Hz')
        self.plot.setLabel('left', 'Magnitud')
        self.plot.setXRange(0, samplerate/2, padding=0)

    def stop(self):
        self.is_stop = not self.is_stop
        # self.timer.stop()
        # self.win.close()

# --- Ventana de comandos ---
from PySide6.QtWidgets import QComboBox, QLabel
class CommandWindow:
    new_serial_data = pyqtSignal(list, name='new serial data')

    def __init__(self):
        self.window = QMainWindow()
        self.widget = QWidget()
        self.layout = QGridLayout(self.widget)
        self.label_port = QLabel('Puerto:')
        self.combo_port = QComboBox()
        self.combo_port.addItems(list_serial_ports())
        self.label_baud = QLabel('Baudrate:')
        self.combo_baud = QComboBox()
        self.combo_baud.addItems(['9600', '115200'])
        self.button_connect = QPushButton('Conectar')
        self.layout.addWidget(self.label_port, 0, 0)
        self.layout.addWidget(self.combo_port, 0, 1)
        self.layout.addWidget(self.label_baud, 1, 0)
        self.layout.addWidget(self.combo_baud, 1, 1)
        self.layout.addWidget(self.button_connect, 2, 0, 1, 2)
        self.window.setCentralWidget(self.widget)
        self.window.setWindowTitle('Comandos')
        self.window.resize(300, 150)
        self.window.show()

        self.serial_thread = SerialReaderThread()

        self.is_connected = False

        self.button_connect.clicked.connect(self.connect_serial)
    
    def close(self):
        self.serial_thread.quit()
        self.window.close()
    
    def connect_serial(self):
        if self.is_connected:
            self.serial_thread.quit()
            self.button_connect.setText('Connect')
            self.serial_thread.close()
            return
        else:   
            port = self.combo_port.currentText()
            baud_rate = int(self.combo_baud.currentText())
            self.serial_thread.set_port(port)
            self.serial_thread.set_baud_rate(baud_rate)
            self.serial_thread.start()

        self.button_connect.setText('Disconect' if not self.is_connected else 'Connect')
        self.is_connected = not self.is_connected

# --- Clase principal ---
class MainWindow:
    def __init__(self):
        self.app = QApplication(sys.argv)
        self.plot_window = PlotWindow()
        self.real_time_audio = RealTimeAudio()
        self.userconfig = UserConfig()
        self.real_time_fft = RealTimeFFT()
        
        self.userconfig.new_settings.connect(self.real_time_audio.set_configuration)
        self.userconfig.start_fft.connect(self.real_time_audio.start)
        self.real_time_audio.new_audio_data.connect(self.real_time_fft.process_audio_data)
        self.real_time_fft.new_fft_data.connect(self.plot_window.update)
        
        self.userconfig.show()

    def run(self):
        if (sys.flags.interactive != 1):
            QApplication.instance().exec()

    def close(self):
        self.plot_window.stop()
        # self.real_time_audio.stop()
        # self.real_time_audio.quit()
        # self.command_window.serial_thread.close()
        self.app.quit()

if __name__ == '__main__':
    main = MainWindow()
    main.run()