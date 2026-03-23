from abc import ABC, abstractmethod
"""
@author Prashantdubeypng
This is the abstract class so we know what thinks we need for Genrating
the ticket;
Last Updated:22/03/2026
"""
class Ticket(ABC):
    """
    @author prashantdubeypng
    @BookTicket is the @Method for Booking the ticket
    @Params are user name ,from , to destigination and train number
    PName = passenger Name,
    Fplace = from destigination
    Tplace = to Designation
    Train_No = train number on which user need the ticket
    Last_upadted:22/03/2026
    """
    @abstractmethod
    def BookTicket(self,PName,Fplace,Tplace,Train_No):
        """In that we are going to genrate the token for the journey"""
        pass
    """
@author prashantdubeypng
@CancelTicket is the main business logic application that is used to 
cancel the user ticket and return the money back to the user source from where
we get the money for the ticket
Tic_obj = Ticket Object which we need to delete
Last_Upadted : 22/03/2026
    """
    @abstractmethod
    def CancelTicket(self,Tic_obj):
        """In that we are taking the TrainTicket Object/instance to delete the ticket"""
        pass
    """
    @author prashantdubeypng
    It is being called from the user interface and calling using the ticket List
    saved in the user , ticket.DetailTicket() , like that
    it will return all the detail of the user and the Train(train number , ticket
    booked destignation , where is the stopage of the ticket holder, ticket details like payment source
    etc.)
    Last_Upadted: 22/03/2026 
    """
    @abstractmethod
    def DeatilTicket(self):
        """in that we have to return all the user and the train detail for 
        which these ticket is booked"""
        pass
    
