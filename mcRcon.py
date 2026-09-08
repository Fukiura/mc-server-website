from mcrcon import MCRcon
from time import sleep

rconIp = '192.168.68.2'
rconPass = 'furina'

class FailedToSendRconCommand(Exception): pass

def sendCommand(cmd, retries=3):
    for _ in range(retries):
        try:
            with MCRcon(rconIp, rconPass) as mcr:
                return mcr.command(cmd)
        except Exception as e: #(OSError, TimeoutError):
            print(e)
            sleep(1)
    raise FailedToSendRconCommand

def hasPlayers():
    try:
        return not "0 of a max" in sendCommand("/list")
    except FailedToSendRconCommand:
        return None

def stop():
    try:
        sendCommand("/stop")
        return "Server has stopped"
    except FailedToSendRconCommand:
        return None
