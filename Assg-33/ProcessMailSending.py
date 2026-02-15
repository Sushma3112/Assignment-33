"""
4. Add Periodic Email Reporting Feature

Automatically send system report through email at regular intervals

Email must contain

*Log file attachement
*Summary of:
    *Total processes
     *Top CPU usage process
      *Top Memory usage processes
       *Top Thread count processes
       * Top Open file processes


"""


import sys
import os
import time
import schedule
import psutil
from email.message import EmailMessage
import smtplib


def CreateLog(FolderName):
    Border = "_"*50
    Ret = False

    Ret = os.path.exists(FolderName)
    if(Ret == True):
        Ret = os.path.isdir(FolderName)
        if(Ret == False):
            print("Unable to create folder")
            return
    else:
        os.mkdir(FolderName)
        
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    FileName = os.path.join(FolderName,"Mail%s.log"%timestamp)
    print(FileName)
    fobj = open(FileName,"w")
    fobj.write(Border+"\n")
    fobj.write("---- Mail Sending Activity -----\n")
    fobj.write("Log created at : "+time.ctime()+"\n")
    fobj.write(Border+"\n")
    
    fobj.write("----------------- System Report ------------------\n")
    fobj.write("CPU Usage: %s %%\n" %psutil.cpu_percent())

    mem = psutil.virtual_memory()
    fobj.write("Memory Usage: %s %% \n"%mem.percent)
    fobj.write(Border+"\n")
    

    total_process = len(psutil.pids())
    fobj.write("Total Processes: %s\n" % total_process)
    fobj.write(Border+"\n")
        
    Data = processScan()

    for info in Data:
        fobj.write("PID : %s %%\n" %info.get("pid"))
        fobj.write("Name: %s %%\n" %info.get("name"))
        fobj.write("Count: %s %%\n" %info.get("file_count"))
        fobj.write("Thread: %s %%\n" %info.get("num_threads"))
    
    return FileName

def processScan():
    print("Process Scan Report")
    process_list=[]
    for proc in psutil.process_iter(attrs=["pid","name","num_threads"]):
        info = proc.info
        try:
            opened_file =proc.open_files()
            file_count = len(opened_file)

            info ={
                "pid": proc.info['pid'],
                "name": proc.info['name'],
                "num_threads":proc.info["num_threads"],
                "file_count": file_count
                }
            process_list.append(info)
                    
        
        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
                pass
    return process_list
#create sending email 
def SendingMail(sender,app_password,receiver,subject,body,logfile):

    msg = EmailMessage()

    msg["from"] = sender
    msg["To"] = receiver
    msg["subject"] = subject
    msg.set_content(body)

    fobj= open(logfile, "rb") 
    file_data = fobj.read()
    file_name = os.path.basename(logfile)

    msg.add_attachment(
        file_data,
        maintype="application",
        subtype="octet-stream",
        filename=file_name
    )

    try:
        smtp = smtplib.SMTP_SSL("smtp.gmail.com",465)
        smtp.login(sender,app_password)
        smtp.send_message(msg)
        smtp.quit()
        
    except smtplib.SMTPAuthenticationError:
        print("Authentication failed. Use Gmail App Password.")
        
       
        return

    print("Mail sent successfully")
# sending process with attach log file
def sendReport():

    logfile=CreateLog(sys.argv[2])
    sender = "patiltestsushma@gmail.com"
    app_password = "wnah gkug zhdq onfr"
    receiver = "patiltestmahi@gmail.com"
    subject = "Test Mail from Python Script"
    body = "Jay Ganesh"

    SendingMail(sender,app_password,receiver,
                
                "Automatic System Report",
                "Please find attached system report.",
                logfile
                )

def main():
    
    Border = "-"*50
    print(Border)
    print("----Mail Sending Activity -----")
    print(Border)
    
    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This scipt is used to : ")
            print("1 : Create automatic logs")
            print("2 : Executes peroidically")
            print("3 : Sends mail with the log")
            print("4 : Store information about processess")
            print("5 : Store information about CPU")
            print("6 : Store information about RAM usage")
            print("7 : Store information about secondary storage")

        elif(sys.argv[1] == "--u" or sys.argv[1] == "--U"):
            print("Use the automation script as")
            print("ScriptName.py TimeInterval DirectoryName")
            print("TimeInterval : The time in minutes for periodic scheduling")
            print("DirectoryName : Name of directory to create auto logs")

        else:
            print("Unable to proceed as there is no such option")
            print("Please use --h or --u to get more details")
    
    # python Demo.py 5 Marvellous
    elif(len(sys.argv) == 3):
        print("Inside projects logic")
        print("Time interval : ",sys.argv[1])  #run task every 5 minutes
        print("Directory name : ",sys.argv[2]) #folder name for logs
        
         # Apply the schedular
        schedule.every(int(sys.argv[1])).minutes.do(sendReport)
        print("Automation Started...")
         
        print("Directory created with name : ",sys.argv[2])  #user iforom cureent execution continus start
        print("Time interval in minutes: ",sys.argv[1])
        print("Press Ctrl + C to stop the execution")

        # Wait till abort

        while True:
            schedule.run_pending()
            time.sleep(1)

    else:
        print("Invalid number of command line arguments")
        print("Unable to proceed as there is no such option")
        print("Please use --h or --u to get more details") 

         
    print(Border)
    print("--------- Thank you for using our script ---------")
    print(Border)
    
if __name__ == "__main__":
    main()