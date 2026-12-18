import os 
import time
import subprocess
import platform
from rich.console import Console
crds = "Made by purpleguy https://github.com/Purplebb46"

nzw = os.getlogin()

print("███╗   ██╗  ███████╗  ██╗  ██╗  ██╗   ██╗  ███████╗")
time.sleep(0.2)
print("████╗  ██║  ██╔════╝  ╚██╗██╔╝  ██║   ██║  ██╔════╝")
time.sleep(0.2)
print("██╔██╗ ██║  █████╗     ╚███╔╝   ██║   ██║  ███████╗")
time.sleep(0.2)
print("██║╚██╗██║  ██╔══╝     ██╔██╗   ██║   ██║  ╚════██║")
time.sleep(0.2)
print("██║ ╚████║  ███████╗  ██╔╝ ██╗  ╚██████╔╝  ███████║")
time.sleep(0.2)
print("╚═╝  ╚═══╝  ╚══════╝  ╚═╝  ╚═╝   ╚═════╝   ╚══════╝")


print("witaj", "\033[35m" + nzw + "\033[0m")




time.sleep(0.1)

while True:
    print("")
    print("1. Steam")
    print("2. Discord")
    print("3. Spotify")
    print("4. YouTube")
    print("5. Przeglądarka (może nie działać!)")
    print("6. info")
    print("7. lista komend")
    print("8. Ustawienia")
    print("9. Wyjście")

    wyb = input(">")


    if wyb == "1":
        os.system("start steam://open/main")
        input("\nklikni enter aby kontynuować")
    elif wyb == "2":
        os.system("start discord://")
        input("\nklikni enter aby kontynuować")
    elif wyb == "3":
        os.system("start spotify://")
        input("\nklikni enter aby kontynuować")
    elif wyb == "4":
        os.system("start https://www.youtube.com/")
        input("\nklikni enter aby kontynuować")
    elif wyb == "5":
        os.system("start https://www.google.com/")
        input("\nklikni enter aby kontynuować")
    elif wyb == "6":
        print("", crds)
        input("\nklikni enter aby kontynuować")
    elif wyb == "7":
        print("fastfetch - podstawowe info o systemie")
        print("pwd - pokazuje gdzie jest program")
        input("\nklikni enter aby kontynuować")
    elif wyb == "8":
       INp = input("Autostart programu (T/N): ")
       if INp == "T":
           subprocess.run(["powershell", "-Command", "New-Item -Path $env:APPDATA\Microsoft\Windows\Start Menu\Programs\Startup -Name 'maszynka.lnk' -ItemType SymbolicLink -Value 'C:\\Users\\{}\\Desktop\\maszynka.py'".format(nzw)])
           print("Success")
           input("\nklikni enter aby kontynuować")
       if INp == "N":
            print("\033[92mOK\033[0m")   
            subprocess.run(["powershell", "-Command", "Remove-Item \"$env:APPDATA\\Microsoft\\Windows\\Start Menu\\Programs\\Startup\\maszynka.lnk\" -ErrorAction SilentlyContinue"])
            input("\nklikni enter aby kontynuować")
    elif wyb == "9":
        break
    elif wyb == "fastfetch":
        print("     ", platform.node())
        print("-----------------")
        print("OS:", platform.system())
        print("Kernel:", platform.release())
        print("Architecture:", platform.machine())
        print("CPU:", platform.processor())
        print("GPU:", platform.uname().machine)
    elif wyb == "pwd":
        print(os.getcwd())

        input("\nklikni enter aby kontynuować")
    else:
        print("\033[91m[ERROR]\033[0m nie ma tego vro")
        input("\nklikni enter aby kontynuować")
