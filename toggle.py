import subprocess
serviceName = "minecraftServer4.service"

def ssh_cmd(_list):
    subprocess.run(['ssh', 'fukiura@192.168.68.2'] + _list)

def turn_on():
    subprocess.run(['wakeonlan', 'D8:BB:C1:1A:5A:33'])

def turn_off():
    ssh_cmd(['sudo', 'poweroff'])

def turn_mc_on():
    ssh_cmd(['sudo', 'systemctl', 'start', serviceName])

def turn_mc_off():
    ssh_cmd(['sudo', 'systemctl', 'stop', serviceName])
