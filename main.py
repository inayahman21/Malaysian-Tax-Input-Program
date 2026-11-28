#main program logic
#1. Develop a user registration and login system using a User ID and IC number. 

import functions as fn

while True:
   print("                                  ")
   print("----- MALAYSIAN TAX SYSTEM REGISTER -----")
   print("A. Register (New User)")
   print("B. Login (Registered User)")
   print("C. Exit")

   choice = input("Choose an option(A,B,C): ").upper()

   #REGISTER 
   if choice == "A":
      USER_ID = input("ENTER USER ID: ")
      USER_IC = (input("ENTER IC NUMBER: "))

      if not fn.check_ic(USER_IC):
         print("INVALID IC NUMBER! MUST BE 12 DIGIT")

      elif fn.register_user(USER_ID, USER_IC):
         print("SUCCESSFULLY REGISTERED",
               "PASSWORD: ", USER_IC[-4:])

      else:
         print("USER ID ALREADY EXIST")

   #LOGIN CHECK
   elif choice == "B":
     USER_ID = input("ENTER USER ID: ")
     USER_PW = str(input("ENTER PASSWORD (last 4 digits IC): "))

     if fn.login_user(USER_ID, USER_PW):
        print("LOGIN SUCCESSFUL!")
        break

     else:
        print("LOGIN FAILED.")

   elif choice == "C":
        print("Exiting program.")
        exit()

   else:
        print("Invalid choice.")
        continue


#SECOND MENU
#TAX CALCULATION MENU & RECORD
while True:
   print("                                  ")
   print("----- MALAYSIAN TAX CALCULATION MENU -----")
   print("A. Calculate Income Tax (YA 2026)")
   print("B. View saved Tax Record")
   print("C. Exit")

   tax_choice = input("Choose an option(A,B,C): ").upper()

   #TAX CALCULATION & RECORD 
   if tax_choice == "A":
      try:
         ANNUAL_INCOME = float(input("ENTER ANNUAL INCOME (RM): "))
         TAX_RELIEF = float(input("ENTER TOTAL TAX RELIEF (RM): "))
         if ANNUAL_INCOME < 0 or TAX_RELIEF < 0:
             print("INVALID OUTPUT! AMOUNT SHOULD BE POSITIVE.")
             continue
      except ValueError:
         print("INVALID INPUT! PLEASE ENTER IN NUMBER")
         continue

      TEST_ID = fn.generate_test_id()
      chargeable_income, TAX_BEFORE_REBATE, TAX_REBATE, FINAL_TAX = fn.tax_calculation(ANNUAL_INCOME, TAX_RELIEF)

        
      row = [[USER_ID, 
              TEST_ID, 
              2026, 
              ANNUAL_INCOME, 
              TAX_RELIEF, 
              chargeable_income, 
              TAX_BEFORE_REBATE, 
              TAX_REBATE, 
              FINAL_TAX]]
      dict_records, df = fn.save_tax_records(row)

      print("\n--- TAX SUMMARY (YA 2026) ---")
      print(f"Test Case ID      : {TEST_ID}")
      print(f"Chargeable Income : RM {chargeable_income:,.2f}")
      print(f"Tax Before Rebate : RM {TAX_BEFORE_REBATE:,.2f}")
      print(f"Tax Rebate        : RM {TAX_REBATE:,.2f}")
      print(f"Final Tax Payable : RM {FINAL_TAX:,.2f}")

      print("\n Python List:", row)
      print(" Python Dictionary:", dict_records)
      print("\n Pandas DataFrame (Table):")
      print(df.to_markdown(index=False, tablefmt="grid"))
      print("--------------------------------")
      print("--------- RECORD SAVED --------!")

   # PILIHAN B: PAPAR REKOD CSV
   elif tax_choice == "B":
        records_df = fn.view_tax_records()
   
        if records_df.empty:
            print("NO TAX RECORDS FOUND.")
        else:
            print("\n----- SAVED TAX RECORDS -----")
            print("\n Pandas DataFrame (Table):")
            print(records_df.to_markdown(index=False, tablefmt="grid"))
            
    # PILIHAN C: KELUAR
   elif tax_choice == "C":
        print("Thank you for using Malaysian Tax System. Goodbye!")
        break
   else:
        print("Invalid choice.")
