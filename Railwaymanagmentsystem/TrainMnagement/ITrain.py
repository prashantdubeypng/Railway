from abc import ABC ,abstractmethod
"""
@author prashantdubeypng
It is the Interface/abstract class for the Train
LastUpdated:22/03/2026"""
class ITrain(ABC):
    """@author prashantdubeypng
    @TrainSeatLeft it is the method tha will return the number of the seat
    left in the train , it is also giving back the seat numbers left that is the future
    LastUpdated: 22/03/2026"""
    @abstractmethod
    def TrainSeatLeft(self,Train_NO):
        pass
    """@author prashantdubeypng
    @TrainDetail is the method that give the details about the train like 
    starting point , time , ending point and timing
    LastUpdated: 22/03/2026"""
    @abstractmethod
    def TrainDetails(self,Train_no):
        pass
    def TrainSchedule(self):
        pass
    