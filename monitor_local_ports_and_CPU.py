#Monitor Local Ports + CPU
import psutil
import socket

def get_local_ports():
    print("🔍 Active ports on 127.0.0.1:")
    for conn in psutil.net_connections(kind='inet'):
        if conn.laddr.ip == '127.0.0.1' and conn.status == 'LISTEN':
            pid = conn.pid
            proc_name = psutil.Process(pid).name() if pid else "Unknown"
            print(f"Port {conn.laddr.port} → PID {pid} ({proc_name})")

def get_cpu_usage():
    cpu = psutil.cpu_percent(interval=1)
    print(f"\n⚙️ Current CPU usage: {cpu}%")

if __name__ == "__main__":
    get_local_ports()
    get_cpu_usage()