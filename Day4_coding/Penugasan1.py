import PySimpleGUI as sg

layout = [
    [sg.Text("Harga:")],
    [sg.Input(key="HARGA")],
    [sg.Text("Kuantitas:")],
    [sg.Input(key="QTY")],
    [sg.Button("Hitung Total")],
    [sg.Text("Total: Rp. 0", key="TOTAL")]
]

window = sg.Window("Hitung Total", layout)

while True:
    event, values = window.read()
    if event == sg.WINDOW_CLOSED:
        break
    if event == "Hitung Total":
        try:
            total = int(values["HARGA"]) * int(values["QTY"])
            window["TOTAL"].update(f"Total: Rp. {total}")
        except:
            window["TOTAL"].update("Input tidak valid")

window.close()
