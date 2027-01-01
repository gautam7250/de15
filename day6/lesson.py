import csv, json, time
from concurrent.futures import ThreadPoolExecutor

# write a CSV file (a table stored as text)
with open("day6/sales.csv", "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["id", "amount"])        # header
    writer.writerows([[1, 50], [2, 70]])     # data rows

# read it back; each row becomes a dictionary
with open("day6/sales.csv") as f:
    rows = list(csv.DictReader(f))
total = sum(int(r["amount"]) for r in rows)  # CSV values are text, so convert
print("total:", total)

# save the result as JSON
with open("day6/result.json", "w") as f:
    json.dump({"total": total}, f)

# threads: wait for several slow tasks at the same time
def download(n):
    time.sleep(1)                            # pretend to wait for a server
    return f"file {n} done"

start = time.time()
with ThreadPoolExecutor(max_workers=3) as pool:
    print(list(pool.map(download, [1, 2, 3])))
print("seconds:", round(time.time() - start, 1))
