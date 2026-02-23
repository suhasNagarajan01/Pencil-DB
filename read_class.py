import json
class read:
   
    def __init__(self , query):
        self.read_query = query.lower()
    
    @staticmethod
    def table_checker(db , table):
        with open(f"./{db}/all_tables.json") as file:
            data = json.load(file).get("tables")
            return (1 if table in data else 0)

    def select(self):
        "select * from table_name"
        "selcet col1 from table_name "
        database_name = None
        table_name = None
        with open("all_dbs.json", "r") as f:
            data = json.load(f)
            database_name = data.get("current_db")

        if str(self.read_query).startswith("select all from"):
            self.read_query = str(self.read_query).replace(" all ", " * ")

        if str(self.read_query).startswith("select * from"):
            updated_query = self.read_query.split("select * from")[1].strip() #sucessfully removes the query part and strips extra spaces 
            # this updated qiery contains our table name for now
            if " where " not in updated_query:
                table_name = updated_query
                flag = self.table_checker(database_name , updated_query )
                if flag :
                    import time
                    a1 = time.time()
                    import pandas as pd
                    data = pd.read_csv(f"./{database_name}/{table_name}.csv", header=0)
                    f = data.to_string(index= False) 
                    a2 = time.time()
                    print("\n\n\n" + f)                    
                    return (101 , f"Records fetched successfuly in {(a2 - a1)*10000 }")
                else:
                    return (300 , f"table : {table_name} not found in database : {database_name}")
                
        elif( ( ( " * " not in str(self.read_query)) and ( " all " not in str(self.read_query))) and (" where " not in str(self.read_query))):
            # select col1 ,  col2 , col3   from  <table_name> 
            import re ,time
            import pandas as pd
            self.read_query = str(self.read_query).lower()
            pattern = r"select\s+(.*?)\s+from"
            pattern2 = r"from\s+(.*)"
            table_name_string = re.search(pattern2 , self.read_query , re.IGNORECASE).group(1).strip()
            fru =  self.table_checker(database_name,table_name_string )
            if not fru:
                    return (300 , f"table : {table_name_string} not found in database : {database_name}")
            
            column_names_string = re.search(pattern , self.read_query , re.IGNORECASE).group(1).strip() # now you have the column names 
            column_names = column_names_string.split(",") # works even when no , is used i.e. for only one column
            column_names = [i.strip() for i in column_names] # removes additional spaces from this 
            a1 = time.time()
            try:
                csv_data = pd.read_csv(f"./{database_name}/{table_name_string}.csv", usecols=column_names , header = 0)
                data = csv_data.to_string(index=False)
                print("\n\n" + data + "\n\n")
                b1 = time.time()
                return (101 , f"successfully executed ! time taken {(b1 - a1)*10000} ms")
            except:
                  return (300 , f"coulmn/s not found table : {table_name_string} in database : {database_name}")
            