import ProcessModule_2 
import sys
import os
import psutil
import time



def OpenFile(logfile):

    Ret = os.path.exists(logfile)

    if Ret == False:
        Ret = os.path.isdir(logfile)
        if Ret == False:
            print("Invalid directory")
            return
    
    
    timestamp = time.strftime("%Y-%m-%d_%H-%M-%S") 
    LogFileName =os.path.join(logfile,"Demo_%s.log" %timestamp)
    fobj = open(LogFileName,"w")
    print(LogFileName)
    Data =ProcessModule_2.processScan()

    for info in Data:
        fobj.write("PID : %s %%\n" %info.get("pid"))
        fobj.write("Name: %s %%\n" %info.get("name"))
        fobj.write("Count: %s %%\n" %info.get("file_count"))

    fobj.close()
def main():
    Border = "-"*50
    print(Border)
    print("---- Process Thread -----")
    print(Border)

   

    if(len(sys.argv) == 2):
        if(sys.argv[1] == "--h" or sys.argv[1] == "--H"):
            print("This scipt is used to : ")
            print("1 : Create automatic logs")
            print("2 : Executes peroidically")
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
        OpenFile(sys.argv[2])

    else:
        print("Invalid number of command line arguments")
        print("Unable to proceed as there is no such option")
        print("Please use --h or --u to get more details") 

    print(Border)
    print("--------- Thank you for using our script ---------")
    print(Border)
    
if __name__ == "__main__":
    main()