import pyttsx3

print("=== Bienvenidos al Sistema de Reconocimiento de Voz para Ciegos ===")

engine = pyttsx3.init()  # Crear motor de voz

# --- CONFIGURACIÓN POR EL USUARIO ---

# Velocidad de la voz
rate_default = engine.getProperty("rate")
print(f"\nVelocidad actual: {rate_default}")
rate = int(input("Ingresa la velocidad deseada (ej: 125, default ~200): "))
engine.setProperty("rate", rate)

# Volumen de la voz
volume_default = engine.getProperty("volume")
print(f"\nVolumen actual: {volume_default}")
volume = float(input("Ingresa el volumen (0.0 = mínimo, 1.0 = máximo): "))
engine.setProperty("volume", volume)

# Listar voces disponibles
voices = engine.getProperty("voices")
print("Voces disponibles:")
for i, v in enumerate(voices):
    print(f"{i}: {v.name} ({v.languages})")

voz_index = int(input("Elige el número de la voz , 0 o 1 o 2: "))
engine.setProperty("voice", voices[voz_index].id)

# (OJO: pitch no siempre funciona en Windows/Mac, sí en Linux con espeak)
try:
    pitch_default = engine.getProperty("pitch")
    print(f"\nTono actual: {pitch_default}")
    pitch = int(input("Ingresa el tono (0 a 100, default 50): "))
    engine.setProperty("pitch", pitch)
except Exception as e:
    print("\n El control de tono puede no estar disponible en tu sistema.")

# --- TEXTO A LEER ---
texto = input("\nEscribe el texto que quieres escuchar: ")

# Reproducir voz
engine.say(texto)
engine.say("Mi velocidad actual de lectura es " + str(rate))
engine.runAndWait()

# Guardar a archivo
guardar = input("\n¿Quieres guardar el audio en un archivo? (si/no): ").lower()
if guardar == "si":
    engine.save_to_file(texto, "salida.mp3")
    engine.runAndWait()
    print("Archivo guardado como 'salida.mp3'")
