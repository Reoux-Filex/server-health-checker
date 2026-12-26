\# Server Health Checker



A small Python program that checks the basic health of a computer or server.

I built it to learn object-oriented programming (OOP) and DevOps.



\## What it does



\- Checks if websites are up or down

\- Shows the free disk space

\- Counts `.log` files older than 7 days

\- Prints the results and saves them to `report.txt`



\## How to run



You need Python 3. No extra packages are needed.



1\. Make a folder named `logs` inside the project folder, if it is not there.

2\. Run:



```

python health\_checker.py

```



\## Example output



```

https://www.google.com is UP (status 200)

https://this-site-does-not-exist.invalid is DOWN (<urlopen error \[Errno 11001] getaddrinfo failed>)

Free disk space: 463.68 GB

Log files older than 7 days: 1

```



The second website is fake on purpose, to show how a DOWN result looks.



\## What I learned



\- Classes, objects and methods

\- One `run()` method in each class, so one loop can run all checks (polymorphism)

\- Handling errors with `try` and `except`

\- Working with files and folders

