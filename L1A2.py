#Take inputs or number of units consumed from the user
units = int(input("Units Consumed? : "))
#Check conditios of units consumed
# then calculateamountandsurchargeaccordingly
#surchargeistaxvalue
#checkforunitslessthan50
if(units < 50):
    amount = units * 2.60
    surcharge = 25
#checkforunitslessthan100
elif(units <= 100):
    amount = 130 + ((units - 50) * 3.25)
    surcharge = 35
#check for unitsless than or equal t0 200
elif(units <= 200):
    amount = 130 + 162.50 + ((units - 100) * 5.26)
    surcharge = 45
#checkforallthecasesotherthanmentioned
#whenunitscosumedaremorethan200
else:
    amount = 130 + 162.50 + 526 + ((units - 200) * 8.45)
    surcharge = 75
#calculateanddisplaythetotalbill
#totalamount=amount+surcharge
total = amount + surcharge
print("\nElectricity Bill = %.2f" %total)