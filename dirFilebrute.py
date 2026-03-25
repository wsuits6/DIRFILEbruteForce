#impoting libraries to use
import requests, threading, urllib3

#Imporing to perform threading 
from queue import Queue

#Disabling SLL warnings
urllib3.disable_warnings()

# creating Queue
found = []; lock = threading.Lock(); queue = Queue()

# File Brute Force Function
def worker(base_url, extensions = ["", ".php", ".html", ".txt", ".bak"]):
    # looping through Queue
    while not queue.empty(): # Loo throug the Queuee if itsnot empty
        word = queue.get()
        for ext in extensions: # extension in the extension list
            url = {f"{base_url}/{word}{ext}"} # passing URL with parameters
            # Error handling 
            try:
                # creatig HTTP GET request
                r = requests.get(url, timeout=3, verify=False,
                                 allow_redirects=False) # Cofig timeout Dont verify URL, and disbale  redirects 
                if  r.status_code not in [404, 400, 410]: # If http status code is not in the  400 HTTP  range 
                    with lock: # print out the Statu code anf the request
                        found.append((r.status_code), url) # Print the positive URL and theur statud  code  
                        print(f"[{r.status_code}] {url}")
            except: pass # no other Error handling
        
        queue.task_done() # queue task done closing threading queue  
        
# DIR brute force function
def dir_brute(base_url, wordlost_path, threads=50):
    # reading file anmes form local file
    with open(wordlost_path) as f:
        # looping through file content
        for line in f:  queue.put(line.strip()) # striping line done to string and adding to Queue
    
    # looping through thread Range
    for _ in range(threads):
        t = threading.Thread(target=worker, args=(base_url,))
        t.daemon = True; t.start()

    queue.join()