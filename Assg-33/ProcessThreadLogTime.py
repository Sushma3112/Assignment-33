"""
1.Add Thread Monitoring Feature

For each running process,display:
* Process Name
* PID
* Number of Threads created by that process

"""

import sys
import os
import time
import threading
import psutil


def ProcessThread(FolderName):
    Border = "-"*50
    

    Ret = False

    Ret = os.path.exists(FolderName)

    if(Ret == True):
        Ret = os.path.isdir(FolderName)
        if(Ret == False):
            print("Unable to create folder")
            return

    else:
        os.mkdir(FolderName)
        print("Directory for log files gets created succesfully")

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S") 
    FileName = os.path.join(FolderName,"Marvellous_%s.log" %timestamp)
    print(FileName)
    fobj = open(FileName,"w")
    fobj.write(Border+"\n")
    fobj.write("---- Process Thread -----\n")
    fobj.write("Log created at : "+time.ctime()+"\n")
    fobj.write(Border+"\n")
    #Thread_id = threading.get_ident()
    
   
    process = psutil.Process(os.getpid())
    
    fobj.write("PID: %s %%\n" % process.pid)
    fobj.write("Process Name: %s %%\n" %process.name())
    fobj.write("Number of Thread:%s %%\n"%process.num_threads())
    #fobj.write("Thread Id:%s %%\n"%Thread_id)
    fobj.write(Border+"\n")
    fobj.write("----------------- End of Log File ----------------\n")
    fobj.write(Border+"\n")


def main():
    Border = "-"*50
    print(Border)
    print("---- Process Thread -----")
    print(Border)

    threads = []
    for _ in range(3):
        thread = threading.Thread()
        threads.append(thread)
        thread.start()

    for thread in threads:
        thread.join()

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This scipt is used to : ")
            print("1 : Create automatic logs")
            print("2 : Executes peroidically")
            print("3 : Sends mail with the log")
            print("4 : Store information about processess")
           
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
        ProcessThread(sys.argv[2])

        

    else:
        print("Invalid number of command line arguments")
        print("Unable to proceed as there is no such option")
        print("Please use --h or --u to get more details") 

    print(Border)
    print("--------- Thank you for using our script ---------")
    print(Border)
    
if __name__ == "__main__":
    main()