import os
def speak(text):
    command = f'powershell -Command "Add-Type -AssemblyName System.Speech; (New-Object System.Speech.Synthesis.SpeechSynthesizer).Speak(\'{text}\')"'
    os.system(command)
if __name__ == '__main__':

    print(" Welcome to the Basic ROBO Speaker ")
    while True:
       x = input("what you want me to speak: ")
       if x.lower()== "q":
           print("BYE Bye freind")
           break
       
       speak(x)



