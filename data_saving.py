import json

def load_account():
    try:
        with open('bank_accounts.json',"r", encoding="UTF_8") as file:
            return json.load(file)
    except(FileNotFoundError, json.JSONDecodeError):
        return[]
    
def save_account(accounts):
    with open('bank_accounts.json',"w",encoding="UTF_8") as file:
        return json.dump(accounts,file,indent=2)

