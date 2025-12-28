import threading
import requests
import time

def download(url):
    print(f"Starting download from {url}")
    resp = requests.get(url)
    print(f"finished download from {url},size :{len(resp.content)} bytes")


urls = [
    "https://httpbin.org/image/png",
    "https://httpbin.org/image/jpeg",
    "https://httpbin.org/image/svg",
    "https://httpbin.org/image/webp",
    "https://httpbin.org/bytes/1024",
    "https://httpbin.org/bytes/2048",
    "https://httpbin.org/bytes/4096",
    "https://httpbin.org/bytes/8192",
    "https://httpbin.org/bytes/16384",
    "https://httpbin.org/bytes/32768",
    "https://httpbin.org/bytes/65536",
    


]

start = time.time()
threads = []

for url in urls:
    t = threading.Thread(target=download, args=(url,))
    t.start()
    threads.append(t)

for t in threads:
    t.join()

end = time.time()

print(f"All downloads completed in {end - start:.2f} seconds")
