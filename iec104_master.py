from pyiec104 import Client

class IEC104Master:
    def __init__(self, ip, port=2404):
        self.client = Client(ip, port)
        self.client.connect()

    def read_loop(self, callback):
        while True:
            asdu = self.client.receive()
            if asdu:
                callback(asdu)

    def send_single_command(self, ioa, value):
        self.client.send_spont(ioa, value)

    def close(self):
        self.client.disconnect()
