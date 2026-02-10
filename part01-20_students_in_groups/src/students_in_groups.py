stydents = int(input("How many students on the course? "))
group = int(input("Desired group size? "))
stydents1 = stydents // group
stydents2 = stydents % group

if stydents2 > 0:
    stydents1 += 1
print(f"Number of groups formed: {stydents1}")
    

