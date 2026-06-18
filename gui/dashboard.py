import PySimpleGUI as sg

layout = [
    [sg.Text("Voltage:"), sg.Text("", key='-VOLT-')],
    [sg.Button("Turn ON", key='-ON-'), sg.Button("Turn OFF", key='-OFF-')],
]

window = sg.Window("SCADA Master", layout)

def update_voltage(value):
    window['-VOLT-'].update(f"{value:.2f} V")

def event_loop(master):
    while True:
        event, _ = window.read(timeout=100)
        if event == sg.WIN_CLOSED:
            break
        elif event == '-ON-':
            master.send_single_command(ioa=1001, value=1)
        elif event == '-OFF-':
            master.send_single_command(ioa=1001, value=0)
