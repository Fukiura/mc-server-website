import toggle
import connection
import communicate
from time import sleep

#in seconds
awaitingPingServerTimeout = 1
awaitingConnectMinecraftTimeout = 1
port = 6726
con = communicate.communication(port)

while True:
    msg = con.listen()
    if msg == "turn on server":
        if not connection.isServerOn():
            toggle.turn_on()
            while not connection.isSshOn():
                sleep(awaitingPingServerTimeout)
        if not connection.isMcServerOn():
            toggle.turn_mc_on()
    
    elif msg == "turn off server" and connection.isServerOn():
        if connection.isMcServerOn():
            toggle.turn_mc_off()
            while connection.isMcServerOn():
                sleep(awaitingConnectMinecraftTimeout)
        toggle.turn_off()
