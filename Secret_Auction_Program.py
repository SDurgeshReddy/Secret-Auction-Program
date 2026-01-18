print("Welcome to the Secret Auction Program!\n")

Bids= {}

def highest_bidder(bidding_record):
    highest_bid = 0
    winner = ""
    for bidder in bidding_record:
        bid_value = bidding_record[bidder]
        if bid_value > highest_bid:
            highest_bid = bid_value
            winner = bidder

    print(f"The highest bidder is {winner} with a bid of ${highest_bid}")

should_end = False

while not should_end:

    name = input("What is your name?: \n")
    bid = int(input("What is your bid?: \n"))
    Bids[name] = bid
    restart = input("Are there any other bid? (Y/N) \n").lower()
    print("\n"*100)
    if restart == "n":
        should_end = True
        print("\nThank you for playing!")
        highest_bidder(Bids)

