#remaind.py sunrise hospitals appointment remainder
# variables
patient =input ("patient name :").strip().title()
#str
doctor ="dr. rao"
#int 
hour = 10
#float 
fee = 500.0
# bool
is_first_visit =True
#calling variables
print(f"hello {patient}, your appointment with {doctor} at {hour}:00 am.")

print(f"consultation fee : RS. {fee:.2F}") 

if is_first_visit:
    print("please bring a photo id and past reports.")
    