#                 #WORKING WITH PATH
# from pathlib import Path

# Path(r"C:\Program Files\Microsoft")

# path = Path("ecommerce/__init__.py")
# path.exists()
# path.is_file()
# path.is_dir()
# print(path.name)
# print(path.stem)
# print(path.suffix)
# print(path.parent)
# path = path.with_name("file.txt")
# print(path)
# print(path.absolute())
# path = path.with_suffix(".txt")
# print(path)

        #WORKING WITH DIRECTORY
# from pathlib import Path


# path = Path("ecommerce")
# # path.exist()
# # path.mkdir()
# # path.rmdir()
# # path.rename("ecommerce")

# for p in path.iterdir():
#     print(p)

# path = Path("ecommerce")
# path.exist()
# path.mkdir()
# path.rmdir()
# path.rename("ecommerce")

# paths = [p for p in path.iterdir()]
# print(paths)

# paths = [p for p in path.iterdir() if p.is_dir()]
# print(paths)

# paths = [p for p in path.iterdir() if p.is_dir()]
# py_files = [p for p in path.glob("*.py")]
# print(py_files)

# paths = [p for p in path.iterdir() if p.is_dir()]
# py_files = [p for p in path.rglob("*.py")]
# print(py_files)



        #WORKING WITH FILES
# from pathlib import Path
# from time import ctime


# path = Path("ecommerce/__init__.py")
# path.exists()
# path.rename("init.txt")
# # path.unlink()
# print(ctime(path.stat().st_ctime))

# print(path.read_text())
# path.write_text("....")
# path.write_bytes()

        #COPYING FILES
# import shutil
# source = Path("ecommerce/__init__.py")
# target = Path()/ "__init__.py"


# source.copy(source, target)
# target.write_text(source.read_text())



        #WORKING WITH ZIP FILES
# from pathlib import Path
# from zipfile import ZipFile

# # with  ZipFile("files.zip", "w") as zip:
# #     for path in Path("ecommerce").rglob("*.*"):
# #         zip.write(path)

# with ZipFile("files.zip") as zip:
#     print(zip.namelist())
#     info = zip.getinfo("ecommerce/__init__.py")
#     print(info.file_size)
#     print(info.compress_size)
#     zip.extractall("extract")



        #WORKING WITH CSV FILES
# import csv


# with open("data.csv", "w") as file:
#     writer = csv.writer(file)
#     writer.writerow(["transaction_id", "product_id", "price_id"])
#     writer.writerow ([1000, 1, 5])
#     writer.writerow ([1001, 2, 15])

# with open("data.csv") as file:
#     reader = csv.reader(file)
    # print(list(reader))
    # for row in reader:
    #     print(row)
    
    
            #WORKING WITH JSON FILE
# import json
# from pathlib import Path


# data = Path("movies.json").read_text()
# movies = json.loads(data)
# print(movies[0]["title"])



            #WORKING WITH SQLITE DATABASE
# import sqlite3
# import json
# from pathlib import Path



# with sqlite3.connect("db.sqlite3") as conn:
#     command = "SELECT * FROM Movies"
#     cursor = conn.execute(command)
#     # for row in cursor:
#     #         print(row)
#     movies = cursor.fetchall()
#     print(movies)



            #WORKING WITH DATA-TIMES
# import time


# def send_emails():
#     for i in range(10000):
#         pass

# start = time.time()    
# send_emails()
# end = time.time()
# duration = end - start
# print(duration)


         #WORKING WITH DATE-TIMES
# from datetime import datetime 
# import time

# dt1 = datetime(2025, 10, 2)
# dt2 = datetime.now()
# dt = datetime.strptime("2025/10/02", "%Y/%m/%d")
# dt = datetime.fromtimestamp(time.time())


# print(f"{dt.year}/{dt.month}")
# print(dt.strftime("%Y/%m"))
# print(dt2 > dt1)


  #WORKING WITH TIMES-DELTA
# from datetime import datetime, timedelta

# dt1 = datetime(2024, 10, 2) + timedelta(days=1, seconds=1000)
# print(dt1)
# dt2 = datetime.now()

# duration = dt2 - dt1
# print(duration)
# print("days", duration.days)
# print("seconds", duration.seconds)
# print("total_seconds", duration.total_seconds())



        #GENERATING RANDOM VALUES
# import random
# import string

# print(random.random())
# print(random.randint(1, 10))
# print(random.choice([1, 2, 3, 4]))
# print(random.choices([1, 2, 3, 4], k=2))
# print(random.choices("abcdefghi", k=5))
# print(",".join(random.choices("abcdefghi", k=4)))
# print("".join(random.choices(string.ascii_letters + string.digits, k=4)))

# print(string.ascii_letters)
# print(string.digits)


# numbers = [1, 2, 3, 4]
# random.shuffle(numbers)
# print(numbers)



                #OPENING A BROWSER
# import webbrowser


# print("Deployment completed")
# webbrowser.open("http://google.com")


            #SENDING EMAILS
# from email.mime.multipart import MIMEMultipart
# from email.mime.text import MIMEText
# from email.mime.image import MIMEImage
# from pathlib import Path
# import smtplib


# message = MIMEMultipart()
# message["from"] = "Olalekan Olayinka"
# message["to"] = "olalekanolalekan16@gmail.com"
# message["subject"] = "This is a text"
# message.attach(MIMEText("Body"))
# message.attach(MIMEImage(Path("ola.png").read_bytes()))

# with smtplib.SMTP(host="smtp.gmail.com", port=587) as smtp:
#     smtp.ehlo()
#     smtp.starttls()
#     smtp.login("testuser@codewitholadola.com", "godovereverything")
#     smtp.send_message(message)
#     print("Sent...")
    
    
    #COMMAND LINE ARGUMENT
# import sys

# if len(sys.argv) == 1:
#     print("USAGE: python3 library.py <password>")
# else:
#     password = sys.argv[1]
#     print("password", password)


    #RUNNING EXTERNAL COMMAND
import subprocess

result = subprocess.run(["ls", "-l"])
print(type(result))