import csv

def read_csv(filename):
    try:
        with open(filename,'r')as f:
            content=csv.reader(f,delimiter=";")
            rows=list(content)
        return rows
            
    except FileNotFoundError:
        return "!!!File not found!!!"
    
def analyze_payroll(rows):
    Total_Employees=0
    Total_Hours=0
    Total_payroll=0
    Total_rate=0
    Average=0
    for row in rows[1:]:
        print(row)
        if len(row)<3:
            continue
        Total_Employees+=1
        Total_Hours+=int(row[1])
        Total_rate+=float(row[2])
        Total_payroll+=int(row[1])*float(row[2])
        Average=Total_rate/Total_Employees
        print("Processing row",row)
    return{"Total Employees:":Total_Employees,
                "Total hours worked:":Total_Hours,
                "Average Hourly rate:":Average,
                "Total payroll cost:":Total_payroll}

def write_report(analysis_results,output_filename):
    try:
        with open(output_filename,'w')as f:
            f.write("Total Employees: " + str(analysis_results["Total Employees:"]) + "\n")
            f.write("Total hours worked:" + str(analysis_results["Total hours worked:"]) + "\n")
            f.write("Average Hourly rate:" + str(analysis_results["Average Hourly rate:"]) + "\n")
            f.write("Total payroll cost:" + str(analysis_results["Total payroll cost:"]) + "\n")

        return "Report written successfully"

    except FileNotFoundError:
        return "File is missing"
    
def main():
    filepath=input("Enter the path of log file:")
    CSV_Reader=read_csv(filepath)
    if CSV_Reader=="!!!File not found!!!":
         print("The file could not be found.\n" \
        " Exiting the program")
         return
    analysis_results=analyze_payroll(CSV_Reader)
    write_report(analysis_results,"report1.txt")
    print("Report has been written to report.txt sucessfully")


if __name__=="__main__":
    main()




