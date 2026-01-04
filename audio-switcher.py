#!/usr/bin/env python3
import subprocess

icons = {
    "Auriculares" : ("Kingston", "Kingston", "/usr/share/icons/elementary-xfce/devices/128/audio-headset.png"),
    "Parlantes" : ("analog", "analog", "/usr/share/icons/Adwaita/256x256/legacy/audio-speakers.png"),
    "Monitor" : ("hdmi", "analog", "/usr/share/icons/Adwaita/256x256/legacy/preferences-desktop-screensaver.png"),
}

comando_lista_outputs = 'pactl list | grep node.name | grep output | sort | uniq | grep -oE "[^ ]*$"'
comando_lista_inputs = 'pactl list | grep node.name | grep input | sort | uniq | grep -oE "[^ ]*$"'
comando_output_actual = 'pactl info | grep "Sink" | grep -oE "[^ ]*$"'
# comando_output_actual = 'pactl info | grep "Destino" | grep -oE "[^ ]*$"'

outputs = subprocess.run(comando_lista_outputs, capture_output=True, text=True, shell=True)
inputs = subprocess.run(comando_lista_inputs, capture_output=True, text=True, shell=True)
output_actual = subprocess.run(comando_output_actual, capture_output=True, text=True, shell=True).stdout

outputs_lista = outputs.stdout.split('\n')
inputs_lista = inputs.stdout.split('\n')


def encontrar_en_lista(cadena, lista):
    ###Devolver el indice del dic icons que contiene la keyword###
    for idx in lista:
        if cadena in idx:
           return idx 


def encontrar_idx(cadena):
    for icon in icons:
        if icons[icon][0] in cadena:
            return icon

def notify(key):
    subprocess.run("pkill xfce4-notifyd", capture_output=True, text=True,shell=True)
    subprocess.run("notify-send -i %s %s" % (icons[key][2], key), capture_output=True, text=True,shell=True)

# if encontrar_idx(output_actual) == 'Monitor':
#     subprocess.run('pactl set-default-sink "%s"' % encontrar_en_lista("analog", outputs_lista), capture_output=True, text=True,shell=True)
#     subprocess.run('pactl set-default-source "%s"' % encontrar_en_lista("analog", inputs_lista), capture_output=True, text=True,shell=True)
#     notify('Parlantes')
# elif encontrar_idx(output_actual) == 'Parlantes':
#     subprocess.run('pactl set-default-sink "%s"' % encontrar_en_lista("Kingston", outputs_lista), capture_output=True, text=True,shell=True)
#     subprocess.run('pactl set-default-source "%s"' % encontrar_en_lista("Kingston", inputs_lista), capture_output=True, text=True,shell=True)
#     notify('Auriculares')
# elif encontrar_idx(output_actual) == 'Auriculares':
#     subprocess.run('pactl set-default-sink "%s"' % encontrar_en_lista("hdmi", outputs_lista), capture_output=True, text=True,shell=True)
#     subprocess.run('pactl set-default-source "%s"' % encontrar_en_lista("analog", inputs_lista), capture_output=True, text=True,shell=True)
#     notify('Monitor')
if encontrar_idx(output_actual) == 'Monitor':
    subprocess.run('pactl set-default-sink "%s"' % encontrar_en_lista("Kingston", outputs_lista), capture_output=True, text=True,shell=True)
    subprocess.run('pactl set-default-source "%s"' % encontrar_en_lista("Kingston", inputs_lista), capture_output=True, text=True,shell=True)
    notify('Auriculares')
elif encontrar_idx(output_actual) == 'Auriculares':
    subprocess.run('pactl set-default-sink "%s"' % encontrar_en_lista("hdmi", outputs_lista), capture_output=True, text=True,shell=True)
    subprocess.run('pactl set-default-source "%s"' % encontrar_en_lista("analog", inputs_lista), capture_output=True, text=True,shell=True)
    notify('Monitor')
else:
    print("No se encontro salida actual")
