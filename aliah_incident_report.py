

running = True
id_of_reporter = 0
completed_report =0
on_progress = 0
while running:
        
        print(" === STUDENT INCIDENT REPORT MANAGEMENT SYSTEM ===")
        print(" 1. Submit a new report ")
        print(" 2. Review all submitted reports ")
        print( "3. Update report status" )
        print(" 4. Count reports by status ")
        print(" 5. Exit")

        response = input("pick a number: ")

        if response == "5":
            break

        id_of_reporter +=1
        completed_report +=0
        on_progress += 0

        if response == "1":
            reporter_name = input("Enter your name: ")
            incident_to_report = input("what incident are you going to report: ")
            priority_type = input("How bad is the icident? (Low/Midium/high): ").lower()
            description_of_incident = input("Enter the what happen: ")
            evidence = input("Do you have any evidence (Y/N): ").lower()
            print("Report submited successfullu")
            print(f"Assigned ID: {id_of_reporter}")
            print("current status: For review")
            

        elif response =="2":
            print("=== ALL SUBMITTED REPORTS === ") 
            print(f"Reporter identity: {reporter_name}")
            print(f"Incident Type: {incident_to_report}")
            print(f"Priority: {priority_type}")
            print(f"Description of incident: {description_of_incident}")
            print(f"Evidence of the incident: {evidence}")
        
            
        elif response == "3":
            print("=== UPDATE REPORT STATUS ===")
            print(f"Report ID: {id_of_reporter}")
            print(f"Reporter Name: {reporter_name} ")
            print(f"Incident Type: {incident_to_report}")
            print(f"Priority: {priority_type}")
            print(f"Description: {description_of_incident}")
            print(f"Evidence Attached: {evidence}")
            print("Report submited successfullu")
            print(f"Assigned ID: {id_of_reporter}")
            print("current status: For review")
            

        elif response == "4":
            print("=== REPORT STATUS COUNTS === ")
            print(f"For Review: {id_of_reporter}")
            print(f"Completed {completed_report}")
            print(f"On Progress: {on_progress}")   
            
        else:
            print("Invalid response try again")
    
            

