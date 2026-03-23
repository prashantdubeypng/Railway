from .Ticket import Ticket
from db_config.db import database
class TicketC(Ticket):
    def __init__(self):
        pass
    def CancelTicket(self, ticket_id):
        pass
    def DeatilTicket(self, ticket_id):
        pass
    def BookTicket(self, PName, Fplace, Tplace, Train_No,userid):
        conn = database.connect()
        try:
            if conn:
                cursor = conn.cursor()
                cursor.execute(f"insert into ticket (pname, fplace, train_no, userid) values ('{PName}', '{Fplace}', '{Train_No}', '{userid}')")
                conn.commit()
                print("Ticket booked successfully")
                cursor.execute(f"select * from train_table where id='{Train_No}'")
                traindata = cursor.fetchall()
                print(traindata)
                return "Success"
        except Exception as e:
            print(e)
        finally:
            cursor.close()

    