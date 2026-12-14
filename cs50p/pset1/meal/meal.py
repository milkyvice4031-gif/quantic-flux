def main():
    t =  input("What time is it ?").lower().strip()
    t = convert(t)

    if  7<=t<=8:
        print("breakfast time")

    elif 12<=t<=13:
        print("lunch time")

    elif 18<=t<=19:
        print("dinner time")

def convert(time):
    if time.endswith("a.m.") and time.startswith("12"):
        time= time.replace("a.m.","")
        hours, minutes = time.split(":")
        time =float(hours)-12 +(float(minutes)/60)


    elif time.endswith("a.m."):
        time=time.replace("a.m.","")
        hours, minutes = time.split(":")
        time =float(hours)+(float(minutes)/60)



    elif time.endswith("p.m.") and time.startswith("12"):
        time=time.replace("p.m.","")
        hours, minutes = time.split(":")
        time =float(hours)+(float(minutes)/60)


    elif time.endswith("p.m."):
        time= time.replace("p.m.","")
        hours, minutes = time.split(":")
        time =float(hours)+12 +(float(minutes)/60)

    else:
        hours, minutes = time.split(":")
        time =float(hours)+(float(minutes)/60)


    return time



if __name__== "__main__":
    main()




