import serial
import serial.tools.list_ports

from PyQt6.QtCore import QThread, pyqtSignal, pyqtSlot

def list_serial_ports():
    ports = serial.tools.list_ports.comports()
    return [port.device for port in ports]

class SerialReaderThread(QThread):

    connection = pyqtSignal(str, name='connection')
    new_data = pyqtSignal(int, name='new_data')
    new_serial_data = pyqtSignal(list, name='new serial data')

    def __init__(self):
        super().__init__()
        self.ser = None
        self.baud_rate = 9600
        self.port = 'COM6'
        self.haveData = False
        self.x = 0
        self.y = 0
        self._running = False
    
    def set_port(self, port):
        self.port = port
    
    def set_baud_rate(self, baud_rate):
        self.baud_rate = baud_rate

    def init_com(self):
        print(f"Inicializando conexión en {self.port} a {self.baud_rate} baudios...")
        try:
            # self.connection.emit("Connecting")
            self.ser = serial.Serial(self.port, self.baud_rate)

            # self.connection.emit("Connected")

            return True
        except:
            print("ERROR")
            # self.connection.emit("Fail")
            return False


    def run(self):
        self._running = True
        if self.init_com():
            while self._running:
                if self.ser is not None and self.ser.is_open:
                    try:
                        if self.ser.in_waiting > 0:
                            data = self.ser.readline().decode('utf-8').strip()
                            self.haveData = True
                            data = data.split(',')
                            self.new_serial_data.emit(data)

                            print(data)

                            if data[0] == '+':
                                print("Esperando instrucciones")
                    except Exception as e:
                        print(f"Error de lectura: {e}")
                        break
        
    def close(self):
        self._running = False
        if self.ser:
            if self.ser.is_open:
                self.ser.close()
            self.ser = None

if __name__ == "__main__":
    ser = serial.Serial("COM8", 115200)

    data = ser.readline().decode('utf-8').strip()
    print(data)
    ser.close()
