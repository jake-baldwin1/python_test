import threading

def run_buggy():
    counters = {"requests": 0}
    barrier = threading.Barrier(2)

    def worker():
        current = counters["requests"]
        barrier.wait()
        counters["requests"] = current + 1

    threads = [threading.Thread(target=worker) for _ in range(2)]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    print("Buggy counter:", counters["requests"])


def run_fixed():
    counters = {"requests": 0}
    lock = threading.Lock()

    def worker():
        with lock:
            counters["requests"] = counters["requests"] + 1

    threads = [threading.Thread(target=worker) for _ in range(2)]

    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()

    print("Fixed counter:", counters["requests"])


if __name__ == "__main__":
    run_buggy()
    run_fixed()