import connection
from time import sleep
import mcRcon

#in seconds
hasPlayersTimeout = 60
noPlayersTimeout = 300
delay = 5

while True:
    result = None
    if connection.isMcServerOn():
        result = mcRcon.hasPlayers()

    if result is None:
        sleep(delay)
    
    elif result is True:
        sleep(hasPlayersTimeout)

    elif result is False:
        sleep(noPlayersTimeout)
        if not mcRcon.hasPlayers():
            connection.send_data("turn off server")