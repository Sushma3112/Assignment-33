import psutil
def processScan():
    print("Process Scan Report")
    process_list=[]
    for proc in psutil.process_iter(attrs=["pid","name"]):
        info = proc.info
        try:
            pid = info["pid"]
            name = info["name"]
            opened_file =proc.open_files()
            file_count = len(opened_file)

            process_list.append(info)
                    
        except psutil.AccessDenied:
             process_list.append({
                "pid": "Access Denied",
                "name": "Access Denied",
                "file_count": "Access Denied"
            })
    return process_list