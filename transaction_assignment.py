# # Assessment 1

with open('transactions.txt','r') as t,\
    open('clean.txt','w') as c,\
    open('error.txt','w') as err:
    t.readline()
    total_lines = 0
    clean_lines = 0
    error_lines = 0
    total_amount = 0
    cat_amount={}
    for line in t:
        total_lines += 1
        u,a,cat=line.split(',')

        try:
            if cat == '' or a == '' or u == '':
                raise ValueError("cannot have empty or null values")
            a=int(a)
            if a<0:
                raise ValueError("amount cannot be negative")
            c.write(f"{line}")
            clean_lines += 1
            total_amount += a
            cat_amount[cat] = cat_amount.get(cat, 0) + a
        except ValueError as e:
            error_lines += 1
            err.write(f"{line} -> {e}\n")
            err.flush()
print()

with open('report.txt','w') as r:
    r.write(f"{total_lines} lines processed\n")
    r.flush()
    r.write(f"{clean_lines} lines cleaned\n")
    r.flush()
    r.write(f"{error_lines} lines error\n")
    r.flush()
    r.write(f"{total_amount} lines processed\n")
    r.flush()
    for cat,amount in cat_amount.items():
        r.write(f"{cat} -> {amount}\n")
        r.flush()
#
# with open("transactions.txt", "r") as t:
#     t1=t.readline()
#     print(t1)
#     print(t.tell())


