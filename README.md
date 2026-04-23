# 🚀 Telegram Proxy Checker

A fast and simple Python tool to collect, verify, and rank Telegram MTProto proxies by latency.

---

## 📌 Features

* 🔄 Automatically updates proxy database from a remote source
* ⚡ Multithreaded proxy checking (fast scanning)
* 📡 Measures real TCP ping for each proxy
* 🏆 Sorts proxies by lowest latency
* 🔗 Generates ready-to-use Telegram proxy links
* 🧵 Optimized worker system for better performance

---

## 📂 Project Structure

```
.
├── main_script.py      # Main checker script
├── proxy_list.txt     # Proxy database (auto-updated)
```

---

## ⚙️ How It Works

1. Downloads fresh proxy list from GitHub
2. Parses server, port, and secret
3. Checks each proxy using TCP connection
4. Measures latency (ping in ms)
5. Sorts results
6. Outputs TOP 10 fastest working proxies

---

## ▶️ Usage

### 1. Install dependencies

```bash
pip install requests
```

### 2. Run the script

```bash
python main_script.py
```

---

## 📊 Example Output

```
25ms | 172.65.102.115:22
Link: tg://proxy?server=172.65.102.115&port=22&secret=...

31ms | 23.88.51.230:443
Link: tg://proxy?server=23.88.51.230&port=443&secret=...
```

---

## 🧠 How Proxy Data Looks

Example from `proxy_list.txt`:

```
tg://proxy?server=172.65.102.115&port=22&secret=xxxx
```

(Real sample data included in project) 

---

## 🛠️ Tech Stack

* Python 3
* `requests`
* `threading`
* `socket`

---

## ⚠️ Notes

* Some proxies may go offline quickly
* Script uses TCP ping, not ICMP
* Large lists may take time depending on `max_workers`

---

## 🔧 Configuration

You can tweak:

```python
max_workers = 50
timeout = 1
```

Higher workers = faster scan, but more load on your system

---

## 📄 License

This project is for educational purposes only.

---

## 👨‍💻 Author

Made with Python and a bit of networking magic ✨
