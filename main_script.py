import time
import socket
import os
import requests
import threading

import urllib3
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

# Check database updates
def update_data():
    url = "https://raw.githubusercontent.com/kort0881/telegram-proxy-collector/main/proxy_all.txt"
    print("Updating data...")

    try:
        ans = requests.get(url, timeout = 10, verify= False)
        if ans.status_code == 200:
            with open ("proxy_list.txt", "w", encoding="utf-8") as f:
                f.write(ans.text)
                print("Data updated successfully!")
        else:
            print("Error while updating database, will be used las database version.")
    except Exception as e:
        print(f"Failed to connect to the server, database cannot be updated. Will be used last version. Error:{e}")

update_data()

#open file and init
proxy_list_file = open("proxy_list.txt" , "rt", encoding = "utf-8")

debug = False
found_any = False
all_workers = []
max_workers = 50
servers_list = []
ports_list = []
secrets_list = []
ping_list = []
proxy_dict = {}

#creating secret , ports and server dict
for proxy in proxy_list_file:
    parts = proxy.split("&")
    if len(parts) >= 3:
        servers_list.append(parts[0][parts[0].find("server=")+7:])
        ports_list.append(parts[1][5:])
        secrets_list.append(parts[2][7:])
        ping_list.append(-1)
proxy_dict = {
    "server": servers_list,
    "port": ports_list,
    "secret": secrets_list,
    "ping": ping_list
}
proxy_list_file.close()


# pinging
def get_ping(server, port, timeout=1):
    start = time.time()
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((server, port))

        sock.close()
        end = time.time()
        return int((end - start)*1000) #in ms
    except:
        return -1

lock = threading.Lock()

def checker(i):
    server = proxy_dict["server"][i]
    port = int(proxy_dict["port"][i])
    res = get_ping(server, port)
    if res and debug > 0:
        print(f"Found alive! {server} - {res}ms")
    proxy_dict["ping"][i] = res
    with lock:
        proxy_dict["ping"][i] = res

print("Initialization check...")

print("Waiting for all workers to finish...")
# optimized pinger
for idx in range(len(proxy_dict["server"])):
    thread_obj = threading.Thread(target= checker, args=(idx,))
    all_workers.append(thread_obj)
    thread_obj.start()

    if len(all_workers) >= max_workers:
        for w in all_workers:
            w.join()
        all_workers = []
        print(f'Checked {idx+1} proxies already!')
for w in all_workers:
    if hasattr(w, 'join'):
        w.join()


combined = list(zip(proxy_dict["ping"], proxy_dict["server"], proxy_dict["port"], proxy_dict["secret"]))
combined.sort(key=lambda pair: pair[0] if pair[0] > 0 else float('inf'))

print('Results (Top 10):')
count = 0
for ping,server, port, secret in combined:
    if ping > 0:
        found_any = True
        clean_secret = secret.split('&')[0]
        link = f"tg://proxy?server={server}&port={port}&secret={clean_secret}"
        print(f"{ping}ms | {server}:{port}")
        print(f"Link: {link}")
        count += 1
        if count >= 10:
            break
if not found_any:
    print("No working proxies found :(")