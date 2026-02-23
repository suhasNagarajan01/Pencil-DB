class Create:
    def __init__(self, query):
        self.create_query = query.lower()

    def create(self):
        import json
        if "database" not in [ i.lower() for i in self.create_query.split(" ") ] :
            
            if "(" not in self.create_query:
                return (498,  f"paranthesis > ( < is missing in the query  !\n" ) # handles NO TABLE NAME ERR
            elif ")" not in self.create_query: 
                return (499,  f"paranthesis > ) < is missing in the query  !\n" ) # handles NO TABLE NAME ERR
            err_test  = self.create_query.split("table")[1].lstrip()
            new_separated_query_0 = self.create_query.split(" ")
            new_separated_query_0.pop(0)
            new_separated_query = new_separated_query_0

        try:

            if new_separated_query[0] == "table" :
                if err_test.startswith("("):
                    return (500,  f"table name is missing in the query !\n" ) # handles NO TABLE NAME ERROR
                table_name = new_separated_query[1]
                new_separated_query = new_separated_query[2::]
                new_separated_query = " ".join(new_separated_query)
                new_separated_query  = new_separated_query[1: -1]
                table_data = {}
                new_separated_query = new_separated_query.split(",") # now each column and its data has been separated 
                for column_specs in new_separated_query:
                    column_specs = column_specs.strip()
                    columnn_name , column_datatype = column_specs.split(" " ,1) # to ensure that data type isnt split to avoid errors
                    column_datatype = column_datatype.lower().strip()
                    if column_datatype not in ["int" ,"string", "tinyint" , "varchar" , "decimal" , "float" , "double "]:
                        return (501 ,  f"WRONG DATA TYPE for {columnn_name} given \n" )# invalid data type error !
                    else:
                        table_data[f"{columnn_name}"] = f"{column_datatype}"
                schema_string = None
                import csv, time 
                a = time.time()
                db_name = None
                with open("all_dbs.json" , "r") as file:
                    data = json.load(file).get("current_db")
                    db_name = data
                    with open(f"./{data}/{table_name}.csv", "a" , newline= '') as f:
                        headers = table_data.keys()
                        writer = csv.DictWriter(f, fieldnames=headers)
                        writer.writeheader() # writes the keys 

                with open(f"./{db_name}/{table_name}_schema.json" , "w") as file:
                    json.dump(table_data, file)

                    
                with open(f"./{db_name}/all_tables.json" , "r") as file:
                    data = json.load(file)
                    f = data.get("tables").append(table_name)
                    data["tables"] = f
                    with open(f"./{db_name}/all_tables.json" , "w") as file_:
                         json.dump(data, file_ , indent = 1)
                
                b = time.time()
                schema_string = f"Records updated  sucessfully in  {(b-a)*1000} miliseconds" 
                return (101 , schema_string)
        except: 
            # now checking query for database 
            if " database " in self.create_query:
                database_name = self.create_query.split(" database ")[1].rstrip()
                #now create a folder with the databasename to store data 
                import os , json , time
                try :
                    a_ = time.time()
                    os.makedirs(database_name , exist_ok= False)
                    a = os.path.abspath(database_name)
                    print(f"database created sucessfully  with path : {a}")
                    with open("all_dbs.json" ,"r") as f:
                        import json
                        data_file = json.load(f)
                        data_file["databases"].append({f"{database_name}" : f"{a}"})
                        with open("all_dbs.json","w") as e:
                            json.dump(data_file, e ,indent= 2)
                    b = time.time()
                    
                    return (101 ,f"\n\n   all_databases list updtated !\n Time taken : {(b-a_)*1000} miliseconds" )
                except Exception as e:
                    print(f"THE DATABASE : {database_name} already exists.\n")

    def insert(self): # errors handling left to be done ! [improper columns handled , testing to be done ]
        import pandas as pd
        import json , time
        database = None
        with open("all_dbs.json" , "r") as file:
                    data = json.load(file).get("current_db")
                    database = data
        new_simplified_query = self.create_query.split(" ")
        table_name = new_simplified_query[2]
        
        csv_data = pd.read_csv(f"./{database}/{table_name}.csv" ,nrows=0 ).columns.tolist()
        query_slice  = new_simplified_query[4:]
        data_slice = " ".join(query_slice).strip()[1: -1].strip() #spaces cleaned data that can be converted to data frame removde the paranthesis 
        data_slice_new = data_slice.split(",")
        temp1 = None
        temp2 = None
        with open(f"./{database}/{table_name}_schema.json", "r") as f:
             data_pack  = json.load(f)
             temp1 = list(data_pack.keys())
             temp2 = list(data_pack.values())
        schema_length = len(temp1)
        if schema_length != len(data_slice_new):
            return (502 , f"given values dont match the  schema of the table {table_name} [total columns: {schema_length} ] ; your query [columns : {len(data_slice_new)})]!")
        # testing_data_types from schema 
        table_metadata = temp2
        final_row = [ ]
        for index ,  data_type in enumerate(table_metadata):
            input_to_add = data_slice_new[index]
            converted_data = None
            try:
              
                if( data_type == "int"):
                     converted_data = int(input_to_add)
                     
                elif( data_type == "decimal"):
                     from decimal import Decimal
                     converted_data = Decimal(input_to_add)
                elif(data_type in ["varchar" , "string" ]) :  
                        converted_data = input_to_add
                elif (data_type in ["double" , "float"]) :
                        converted_data = float(input_to_add)  # float is by default 64 bit so all have same precison  
                            #pass
                elif (data_type == "tinyint") :
                     target = int(input_to_add)
                     if (-128 <= target <= 127):
                          # proceeed becuase we are taking it as signed 
                          converted_data = target
                     elif target <= 255 : # unsigned case 
                          converted_data = target
                     else: 
                          return (503 , f"tiny int range exceed for the value {input_to_add}") 
                final_row.append(converted_data) 
                
            except Exception as e :
                return (504 , f"{data_type} range exceed for the value {input_to_add}")
    
        a = time.time()
        df_frame = pd.DataFrame([final_row], index = None)
        df_frame.to_csv(f"./{database}/{table_name}.csv" ,lineterminator = "\n" ,index = False, header = False, mode = "a")
        b = time.time()
        schema_string = f"Records updated  sucessfully in  {(b-a)*1000} miliseconds" 
        return (101 , schema_string)
       
        # addding the index = fale shows us that the columns indices wont be adeed
       

        