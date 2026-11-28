import pandas as pd
import numpy as np

USERS_FILE = "users.csv"
TAX_RECORDS_FILE = "tax_records.csv"

TAX_COLUMNS = [ "USER ID", 
               "TEST CASE ID", 
               "YEAR OF ASSESSMENT", 
               "ANNUAL INCOME", 
               "TOTAL TAX RELIEF", 
               "CHARGEABLE INCOME", 
               "TAX BEFORE REBATE", 
               "TAX REBATE", 
               "FINAL TAX PAYABLE"]

#CHECK IC
def check_ic(USER_IC):
    cleaned_ic = USER_IC.replace("-", "").replace(" ", "")
    return len(cleaned_ic) == 12 and cleaned_ic.isdigit()

#REGISTER FUNCTION
def register_user(USER_ID, USER_IC):
    cleaned_ic = USER_IC.replace("-", "").replace(" ", "")
    try:
        df = pd.read_csv("users.csv", dtype = str)
    except Exception:
        df = pd.DataFrame(columns=["USER ID", "USER IC"])

    if USER_ID in df["USER ID"].values:
        return False
    
    new_data = pd.DataFrame([{"USER ID": USER_ID, "USER IC": cleaned_ic}])
    df = pd.concat([df, new_data], ignore_index = True)
    df.to_csv("users.csv", index = False)
    return True

#LOGIN USERS FUNCTION
def login_user(USER_ID, USER_PW):
    try:
        df = pd.read_csv("users.csv", dtype = str)
    except Exception:
        return False

    USER = df[df["USER ID"] == USER_ID]
    if USER.empty:
        return False

    ic = str(USER.iloc[0]["USER IC"])
    return USER_PW == ic[-4:]


#TAX CALCULATION FUNCTION
def generate_test_id():
    try:
        df = pd.read_csv(TAX_RECORDS_FILE)
        next_num = len(df) + 1

    except Exception:
        next_num = 1

    return f"T{next_num:02d}"

def tax_calculation (ANNUAL_INCOME, TAX_RELIEF):
    chargeable_income = max(0.0, ANNUAL_INCOME - TAX_RELIEF)   

    if chargeable_income <= 5000:
        TAX_BEFORE_REBATE = 0.0
    elif chargeable_income <= 20000:
        TAX_BEFORE_REBATE = (chargeable_income - 5000) * 0.01
    elif chargeable_income <= 35000:
        TAX_BEFORE_REBATE = (150) + (chargeable_income - 20000) * 0.03
    elif chargeable_income <= 50000:
        TAX_BEFORE_REBATE = (600) + (chargeable_income - 35000) * 0.06
    elif chargeable_income <= 70000:
        TAX_BEFORE_REBATE = (1500) + (chargeable_income - 50000) * 0.11
    elif chargeable_income <= 100000:
        TAX_BEFORE_REBATE = (3700) + (chargeable_income - 70000) * 0.19
    elif chargeable_income <= 400000:
        TAX_BEFORE_REBATE = (9400) + (chargeable_income - 100000) * 0.25
    elif chargeable_income <= 600000:
        TAX_BEFORE_REBATE = (84400) + (chargeable_income - 400000) * 0.26
    elif chargeable_income <= 2000000:
        TAX_BEFORE_REBATE = (136400) + (chargeable_income - 600000) * 0.28
    else:
        TAX_BEFORE_REBATE = (528400) + (chargeable_income - 2000000) * 0.30

    if chargeable_income <= 35000:
        TAX_REBATE =min(400.0, TAX_BEFORE_REBATE)
    else:
        TAX_REBATE = 0.0

    FINAL_TAX = max(0.0, TAX_BEFORE_REBATE - TAX_REBATE)

    return(round (chargeable_income, 2),
           round (TAX_BEFORE_REBATE, 2),
           round (TAX_REBATE, 2),
           round(FINAL_TAX, 2))


def save_tax_records(records_list):
    dict_list = [dict(zip(TAX_COLUMNS, row)) for row in records_list]
    new_df = pd.DataFrame(dict_list, columns = TAX_COLUMNS)

    try:
        old_df = pd.read_csv(TAX_RECORDS_FILE)
        df = pd.concat([old_df, new_df], ignore_index = True)
    except Exception:
        df =new_df

    df.to_csv(TAX_RECORDS_FILE, index = False)
    return dict_list, df

def view_tax_records():
    try: 
        return pd.read_csv(TAX_RECORDS_FILE)
    except Exception:
        return pd.DataFrame(columns = TAX_COLUMNS)