import os
import time
import shutil

VAULT = "AI_Employee_Vault"

INBOX = os.path.join(VAULT,"Inbox")
NEEDS = os.path.join(VAULT,"Needs_Action")

print("AI Employee Watcher Started")

while True:

    files = os.listdir(INBOX)

    for file in files:

        source = os.path.join(INBOX,file)
        destination = os.path.join(NEEDS,file)

        if os.path.isfile(source):

            shutil.move(source,destination)

            print("Moved:",file)

    time.sleep(5)