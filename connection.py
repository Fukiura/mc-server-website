import socket
import subprocess
import sys
mcIp = '192.168.68.2'
mcPort = 10101
srvIp = mcIp
mntrPort = 6726
mcVpsIp = '150.136.108.17'
mcVpsPort = 10101

def __check_connection(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as con:
            con.settimeout(1.0)
            con.connect((ip, port))
            return True
    except TimeoutError as e:
        return False
    except ConnectionRefusedError as e:
        return False
    except OSError as e:
        return False

def send_data(chars):
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.connect(('127.0.0.1', mntrPort))
    sock.send(chars.encode())
    sock.close()

def isMcServerOn():
    return __check_connection(mcIp, mcPort)

def isMcServerOnOverVPS():
    return __check_connection(mcVpsIp, mcVpsPort)
    
def isServerOn():
    if sys.platform == "win32":
        result = subprocess.run(['ping', '-w', '1', srvIp], stdout=subprocess.DEVNULL)
    else:
        result = subprocess.run(['ping', '-c', '1', '-w', '1', srvIp], stdout=subprocess.DEVNULL)
    if result.returncode == 0:
        return True
    else:
        return False

def isSshOn():
    return __check_connection(srvIp, 22)

#Testing
if __name__=="__main__":
    isServerOn()