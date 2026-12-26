import threading


def thread_join(thread):
    for i in threads.keys():
        if thread in i:
            try:
                threads[i].join()   
            except RuntimeError as e:
                if e == "cannot join thread before it is started":
                    continue

def thread_join_all():
    Running = True
    while Running:
        for thread in threads.values():
            if thread.is_alive():
                try:
                    thread.join()
                except:
                    break
                else:
                    Running = False


# WRAPPERS
threads = {}
def thread_run(func):
    def wrapper(*args):
        thread = threading.Thread(target=func, args=args)
        threads[str(func)] = thread
        thread.start()
    return wrapper
