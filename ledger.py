def find_account_index(account_ids, account_id):
    for i, acc in enumerate(account_ids):
        if acc == account_id:
             return i
    return -1
        
def process_ledger(initial_accounts, initial_balances, transactions):
    account_ids = initial_accounts.copy()
    account_balances = initial_balances.copy()    #list  malumot saqlash .copy shu listdan yangi nusxa yaratish
    for transaction in transactions:
        command = transaction[0]
        account_id = transaction[1]
        amount = transaction[2] if len(transaction) > 2 else 0
 #appeand element qo'shish       
#must use your find_account_index helper function to locate accounts.      
        if command == "OPEN":
          if find_account_index( account_ids , account_id) == -1:
              account_ids.append(account_id)
              account_balances.append(amount)
        elif command == "DEPOSIT" :
            index = find_account_index(account_ids, account_id) 
            if index != -1:   # if index not == -1
                account_balances[index] += amount
        elif command == "WITHDRAW" :
             index = find_account_index(account_ids, account_id)
             if index != -1 and account_balances[index] >= amount:  
               account_balances[index] -= amount
    return account_ids, account_balances          
                
accounts = ["ACC-001", "ACC-002", "ACC-003"]
balances = [500.00, 1200.00, 250.00]
daily_transactions = [
    ["DEPOSIT", "ACC-001", 150.00],
    ["WITHDRAW", "ACC-002", 250.00],
    ["WITHDRAW", "ACC-003", 300.00], # This should fail (insufficient funds)
    ["OPEN", "ACC-004", 1000.00],
    ["DEPOSIT", "ACC-002", 50.00]
]

# When you call your function:
final_accounts, final_balances = process_ledger(accounts, balances, daily_transactions)
print(final_accounts)
print(final_balances)