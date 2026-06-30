print("Welcome to Pizza Deliveries!")
size = input("What size pizza do you want? S, M or L: ").upper()
pepperoni = input("Do you want extra pepperoni? Y or N: ").upper()
extra_cheese = input("Do you want extra cheese? Y or N: ").upper()

bill = 0

if size == "S":
    bill += 15
elif size == "M":
    bill += 20
elif size == "L":
    bill += 25
else: 
    print("You typed the wrong inputs.")

if pepperoni == "Y":
    if size == "S":
        bill += 2
    else:
        bill += 3

if extra_cheese == "Y":
    bill += 1

print("\n#### ORDER SUMMARY ####")
print(f"Size: {size}")
print(f"Extra Pepperoni: {pepperoni}")
print(f"Extra Cheese: {extra_cheese}")
print(f"Total Bill: ${bill}")
print("---------------------\n")

confirm = input("Is this order correct? Y or N: ").upper()

if confirm == "Y":
    art = r"""                         ___
                        |  ~~--.
                        |%=@%%/
                        |o%%%/
                     __ |%%o/
               _,--~~ | |(_/ ._
            ,/'  m%%%%| |o/ /  `\.
           /' m%%o(_)%| |/ /o%%m `\
         /' %%@=%o%%%o|   /(_)o%%% `\
        /  %o%%%%%=@%%|  /%%o%%@=%%  \
       |  (_)%(_)%%o%%| /%%%=@(_)%%%  |
       | %%o%%%%o%%%(_|/%o%%o%%%%o%%% |
       | %%o%(_)%%%%%o%(_)%%%o%%o%o%% |
       |  (_)%%=@%(_)%o%o%%(_)%o(_)%  |
        \ ~%%o%%%%%o%o%=@%%o%%@%%o%~ /
         \. ~o%%(_)%%%o%(_)%%(_)o~ ,/
           \_ ~o%=@%(_)%o%%(_)%~ _/
             `\_~~o%%%o%%%%%~~_/'
                `--..____,,--'"""
    print(art)
    print("\n###############################################")
    print(f" ## Order confirmed! Your final bill is: ${bill}. ##")
    print("###############################################")
    print("Thank you for your order! Your pizza is being prepared...")
else:
    print("\n###############################################")
    print(" ## Order canceled. Let's try again! ##")
    print("###############################################")
