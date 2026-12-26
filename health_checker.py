import urllib.request
import shutil
import os
import time
from datetime import datetime

class WebsiteCheck:
    def __init__(self,url):
        self.url = url

    def run(self):
        try:
            response = urllib.request.urlopen(self.url, timeout=5)
            return f"{self.url} is UP (status {response.status})"
        except OSError as error:
            return f"{self.url} is DOWN ({error})"
class DiskSpaceCheck:
    def run(self):
        usage = shutil.disk_usage(".")
        free_gb = usage.free/(1024 ** 3)
        return f"Free disk space: {free_gb:.2f} GB"

class LogCheck:
    def __init__(self,folder):
        self.folder = folder

    def run(self):
        count = 0
        cutoff = time.time() - 7*24 * 60 * 60
        for name in os.listdir(self.folder):
            path = os.path.join(self.folder, name)
            if name.endswith(".log") and os.path.getmtime(path)<cutoff:
                count=count+1
        return f"Log files older then 7 day: {count}"

checks = [
    WebsiteCheck("https://www.google.com"),
    WebsiteCheck("https://this-site-does-not-exist.invalid"),
    DiskSpaceCheck(),
    LogCheck("logs"),
]


disk_check = DiskSpaceCheck()
result = disk_check.run()
print(result)

# web_check = WebsiteCheck("https://www.google.com")
# # print(web_check.run())

# bad_check = WebsiteCheck("https://this-site-does-not-exist.invalid")
# # print(bad_check.run())

log_check = LogCheck("logs")
print(log_check.run())



with open("report.txt", "w") as report:
    for check in checks:
        result = check.run()
        print(result)
        report.write(result+"\n")
