from Ticketgenration.TicketC import TicketC
from TrainMnagement.Train import train
class main():
    ticket = TicketC()
    tra = train.addTrain("shudha",12345)
    print(tra)
    ticket.BookTicket("prashantdubey","ranchi","ghazipur",12345,234566)



if __name__ == "__main__":
    main()

