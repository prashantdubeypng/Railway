from .ITrain import ITrain
from db_config.db import database
"""
@Author prashantdubeypng
This class is the child class of the ITrain
these it there to handle all the logic realted to Train
singletonClass Principle ✅
"""
class Train(ITrain):
    def TrainSeatLeft(self, Train_NO):
        pass

    def TrainDetails(self, Train_no):
        conn = database.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute("SELECT * from train where id=${Train_no}")
                data = cursor.fetchall()
                return data
            except Exception as e:
                print(e)
            finally:
                cursor.close()
    def addTrain(self,TrainName,TRainnumber):
        conn = database.connect()
        if conn:
            try:
                cursor = conn.cursor()
                cursor.execute(f"insert into train_table (name, train_number) values ('{TrainName}', '{TRainnumber}')")
                conn.commit()
                return "Train added successfully"
            except Exception as e:
                print(e)
            finally:
                cursor.close()
        
train = Train()
        