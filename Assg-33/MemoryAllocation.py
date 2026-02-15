"""
3.Add Actual Memory Allocation Feature

Display real memory usage of each process:

* Rss(Resident Set Size - actual RAM used)
* VMS (Virtual Memory)
* Memory Persentage
"""
import os
import sys
import schedule
import time
import psutil

def CreateLog(FolderName):
    Border = "_"*50
    Ret = False

    Ret = os.path.exists(FolderName)
    if Ret == True:
        Ret = os.path.isdir(FolderName)
        if Ret == False:
            print("Unable to create log")
            return
    else:
        os.mkdir(FolderName)
        print("Directory for log files gets created succesfully") 

    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S")
    FileName = os.path.join(FolderName,"MemoryAllocation%s.log"%timestamp)
    print("Log file create successfully",FileName)
    fobj = open(FileName,"w")

    fobj.write(Border+"\n")
    fobj.write("----  Memory Allocation Feature -----\n")
    fobj.write("Log created at : "+time.ctime()+"\n")
    fobj.write(Border+"\n")
    
    fobj.write("----------------- System Report ------------------\n")

    mem = psutil.virtual_memory()
    #print("RAM usage : ",mem.percent)
    fobj.write("RAM usage : %s %%\n" %mem.percent)
    fobj.write(Border+"\n")

    Data= ProcessScan()
    for info in Data:
        fobj.write("PId: %s %%\n" %info.get("pid"))
        fobj.write("Process Name: %s %%\n" %info.get("name"))
        fobj.write("Memory %% : %.2f\n" %info.get("memory_percent"))
        fobj.write("Rss Memory %% : %.2f\n" %info.get("rss_memory"))
        fobj.write("Vms Memory %% : %.2f\n" %info.get("vms_memory"))

def ProcessScan():
    listprocess =[]
    
    for proc in psutil.process_iter():
        try:
            
            info = proc.as_dict(attrs=["pid","name"])
            info["rss_memory"] = proc.memory_info().rss / (1024 * 1024)  # Convert to MB 
            info["vms_memory"] = proc.memory_info().vms / (1024 * 1024) 
            
            info["memory_percent"] = proc.memory_percent()
            listprocess.append(info)
            listprocess.sort(key=lambda x: x['rss_memory'], reverse=True)

        except (psutil.NoSuchProcess, psutil.AccessDenied, psutil.ZombieProcess):
            pass
    return listprocess[:10]

def main():
    
    Border = "-"*50
    print(Border)
    print("---- Marvellous Platform Surveillance System -----")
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
        schedule.every(int(sys.argv[1])).minutes.do(CreateLog,sys.argv[2])
         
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