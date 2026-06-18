from iec104_master import IEC104Master
from gui.dashboard import update_voltage, event_loop
from utils.parser import parse_asdu
import threading

def handle_asdu(asdu):
    data = parse_asdu(asdu)
    if data and data['type'] == 'analog' and data['ioa'] == 100:
        update_voltage(data['value'])

if __name__ == "__main__":
    master = IEC104Master("192.168.1.100")  # Replace with your RTU IP

    threading.Thread(target=master.read_loop, args=(handle_asdu,), daemon=True).start()
    event_loop(master)

    master.close()
