from flask import Flask, jsonify, send_from_directory, request
import csv, time, os, threading, socket, platform, uuid
from datetime import datetime
import psutil

app = Flask(__name__, static_folder="static")

DATA_DIR = r"D:\networktraffic\network_traffic\data"
os.makedirs(DATA_DIR, exist_ok=True)

FIELDS = [
    "username","hostname","login_time","logout_time","status",
    "cpu_usage_percent","ram_usage_percent","disk_usage_percent",
    "process_count","active_connections",
    "bytes_sent","bytes_received",
    "protocols",
    "os_info","mac_address","local_ip",
    "accessed_website_ips","security_status"
]

def today_csv():
    return os.path.join(DATA_DIR, f"system_{datetime.now().date()}.csv")


def get_protocols():
    protocols=set()

    try:
        conns=psutil.net_connections()

        for c in conns:

            if c.type==socket.SOCK_STREAM:
                protocols.add("TCP")

            elif c.type==socket.SOCK_DGRAM:
                protocols.add("UDP")

            if c.laddr:
                port=c.laddr.port

                if port==80:
                    protocols.add("HTTP")
                elif port==443:
                    protocols.add("HTTPS")
                elif port==53:
                    protocols.add("DNS")
                elif port==21:
                    protocols.add("FTP")
                elif port==22:
                    protocols.add("SSH")
                elif port==25:
                    protocols.add("SMTP")

    except:
        pass

    if not protocols:
        return "None"

    return ",".join(protocols)


def get_system_info():
    mac = ':'.join(['{:02x}'.format((uuid.getnode() >> i) & 0xff)
                    for i in range(0, 8*6, 8)][::-1])

    try:
        local_ip = socket.gethostbyname(socket.gethostname())
    except:
        local_ip = "Unavailable"

    net = psutil.net_io_counters()

    return {
        "cpu_usage_percent": psutil.cpu_percent(interval=1),
        "ram_usage_percent": psutil.virtual_memory().percent,
        "disk_usage_percent": psutil.disk_usage('/').percent,
        "process_count": len(psutil.pids()),
        "active_connections": len(psutil.net_connections()),
        "bytes_sent": net.bytes_sent,
        "bytes_received": net.bytes_recv,
        "protocols": get_protocols(),
        "os_info": platform.system()+" "+platform.release(),
        "mac_address": mac,
        "local_ip": local_ip,
        "accessed_website_ips": "None",
        "security_status": "Firewall Enabled"
    }

def write_csv():
    file = today_csv()
    exists = os.path.isfile(file)

    row = {
        "username": os.getlogin(),
        "hostname": socket.gethostname(),
        "login_time": datetime.now().strftime("%H:%M:%S"),
        "logout_time": "",
        "status": "Active",
        **get_system_info()
    }

    with open(file, "a", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=FIELDS)
        if not exists:
            w.writeheader()
        w.writerow(row)

def monitor():
    while True:
        write_csv()
        time.sleep(300)

@app.route("/")
def index():
    return send_from_directory("static", "index.html")

@app.route("/data")
def data():
    date = request.args.get("date")
    result = []

    if not date:
        return jsonify(result)

    file = os.path.join(DATA_DIR, f"system_{date}.csv")
    if not os.path.isfile(file):
        return jsonify(result)

    with open(file, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            result.append({k: (r.get(k) or "") for k in FIELDS})

    return jsonify(result)

@app.route("/traffic")
def traffic():
    date = request.args.get("date")
    start = request.args.get("start")
    end = request.args.get("end")

    res = []
    file = os.path.join(DATA_DIR, f"system_{date}.csv")
    if not os.path.isfile(file):
        return jsonify(res)

    with open(file, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            t = r.get("login_time")
            if t and start <= t <= end:
                res.append({
                    "time": t,
                    "sent": int(r.get("bytes_sent") or 0),
                    "recv": int(r.get("bytes_received") or 0)
                })
    return jsonify(res)

if __name__ == "__main__":
    threading.Thread(target=monitor, daemon=True).start()
    app.run(host="127.0.0.1", port=5000, debug=False)