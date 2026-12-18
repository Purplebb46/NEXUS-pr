import os 
import time
import subprocess
import platform
from rich.console import Console
from colorama import Fore, Back, Style, init
import ctypes
import getpass     
crds = Style.BRIGHT + Fore.RED + "Made by purpleguy https://github.com/Purplebb46" + Style.RESET_ALL + Style.RESET_ALL

nzw = Style.BRIGHT + Fore.MAGENTA + os.getlogin() + Style.RESET_ALL






print(Style.BRIGHT + "███╗   ██╗  ███████╗  ██╗  ██╗  ██╗   ██╗  ███████╗")
time.sleep(0.2)
print(Style.BRIGHT + "████╗  ██║  ██╔════╝  ╚██╗██╔╝  ██║   ██║  ██╔════╝")
time.sleep(0.2)
print(Style.BRIGHT + "██╔██╗ ██║  █████╗     ╚███╔╝   ██║   ██║  ███████╗")
time.sleep(0.2)
print(Style.BRIGHT + "██║╚██╗██║  ██╔══╝     ██╔██╗   ██║   ██║  ╚════██║")
time.sleep(0.2)
print(Style.BRIGHT + "██║ ╚████║  ███████╗  ██╔╝ ██╗  ╚██████╔╝  ███████║")
time.sleep(0.2)
print(Style.BRIGHT + "╚═╝  ╚═══╝  ╚══════╝  ╚═╝  ╚═╝   ╚═════╝   ╚══════╝")


print(Style.BRIGHT + "witaj", nzw + Style.RESET_ALL)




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
    print("9. muza")
    print("10. Wyjście")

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
        print("clear - czysci terminal")
        input("\nklikni enter aby kontynuować")
    elif wyb == "8":
        import getpass

        INp = input("Autostart programu (T/N): ").strip().upper()

        if INp == "T" or INp == "t":
            user = getpass.getuser()
            skrypt = os.path.abspath(__file__)
            startup = os.path.join(
                os.environ["APPDATA"],
                "Microsoft", "Windows", "Start Menu", "Programs", "Startup"
            )
            lnk = os.path.join(startup, "maszynka.lnk")

            pythonw = os.path.join(os.path.dirname(os.sys.executable), "pythonw.exe")
            if not os.path.exists(pythonw):
                pythonw = os.sys.executable

            ps = f'''
$s = (New-Object -ComObject WScript.Shell).CreateShortcut("{lnk}")
$s.TargetPath = "{pythonw}"
$s.Arguments = '"{skrypt}"'
$s.WorkingDirectory = "{os.path.dirname(skrypt)}"
$s.Save()
'''
            subprocess.run(["powershell", "-Command", ps], check=True)
            print("\033[92mSuccess\033[0m")
            input("\nkliknij enter aby kontynuować")

        elif INp == "N" or INp == "n":
            lnk = os.path.join(
                os.environ["APPDATA"],
                "Microsoft", "Windows", "Start Menu", "Programs", "Startup",
                "maszynka.lnk"
            )
            if os.path.exists(lnk):
                os.remove(lnk)
                print("\033[92mOK\033[0m")
            else:
                print("\033[93mautostart nie był właczony\033[0m")
            input("\nkliknij enter aby kontynuować")

        else:
            print("\033[91m[ERROR]\033[0m zły wybor (T/N)")
            input("\nkliknij enter aby kontynuować")
    elif wyb == "9":
       inw = input("TEST (T/N): ")
       if inw == "T" or inw == "t":
           os.startfile("spotify:track:5P2d7ZaYiwUaMXfjoZfyH3")
    elif wyb == "jebac":
        while True:
            ctypes.windll.user32.MessageBoxW(
                0,
                "nie przeklinaj",
                "Nie przeklinaj",
                0x10
            )



    elif wyb == "10":
        break
    elif wyb == "fastfetch":
        print("     ", platform.node())
        print("-----------------")
        print("OS:", platform.system())
        print("Kernel:", platform.release())
        print("Architecture:", platform.machine())
        print("CPU:", platform.processor())
        print("GPU:", platform.uname().machine)
        input("\nklikni enter aby kontynuować")
    elif wyb == "pwd":
        print(os.getcwd())
        input("\nklikni enter aby kontynuować")

    elif wyb == "clear":
        os.system("cls")
        input("\nklikni enter aby kontynuować")
    else:
        print("\033[91m[ERROR]\033[0m nie ma tego vro")
        input("\nklikni enter aby kontynuować")


