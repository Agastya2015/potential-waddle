print("WELCOME TO THE DRIVER'S LICENSE ELIGIBILITY CHECKER!!")
print(".............................................................")

age = int(input("Enter your age: "))

if age >= 18:
    print("You can get A DRIVER'S LICENSE!!🥳🎉🎈")

else:
    print("You will have to wait for {0} more years kiddo... 😔😔😔".format(18-age))

    if age >= 16:
        print("But you can get a LEARNER'S PERMIT!!😉😉😉")

if age >= 500:
            print("WAITTT.....aren't you a bit too old to get a license???")

if age < -1: 
                print("Just put the correct age kid... 😑😑😑")