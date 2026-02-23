class QueryProcessor:
    def __init__(self , query_to_proccess ):
        self.query = query_to_proccess

    def query_validator(self):
        lower_query = self.query.lower()
        keywords = ["create", "insert", "use","update" , "select", "alter"  , "add" , "sum" , "variance" , "mean" , "maximum" , "minimum"]
        lower_query_list = lower_query.split(" ")
        keyword = lower_query_list[0]
        if (keyword == "create"):
                from create_class import Create
                fro = Create(self.query)
                temp  = fro.create()
                code = temp[0]
                message = temp[1]
                if code in [ 498 , 499, 500 , 501 ] :
                     # respective erros with message provided 
                     return (code , message)
        
                if code == 101:
                     # error with data type of coulmns in table schema definition 
                     return (code , message )
        elif (keyword == "use"):
             query_ = self.query.lower()
             query_1  =  query_.split(" ")
             if "database" != query_1[1].strip():
                  return (45 , "missing keyword datbase in query !")
             
             else:
                  from db_changer import UseDB

                  db_name_to_use = query_1[2].strip()
                  flr = UseDB(db_name_to_use).use_DB()
                  code = flr[0]
                  message =flr[1]
                  return (code , message )
             
        elif (keyword == "insert"):
                from create_class import Create
                fro = Create(self.query)
                temp  = fro.insert()
                code = temp[0]
                message = temp[1]
                if code in [ 502,503,504] :
                     # respective erros with message provided 
                     return (code , message)
        
                if code == 101:
                     # error with data type of coulmns in table schema definition 
                     return (code , message ) 


        elif (keyword == "select"):
                from read_class import read
                fro = read(self.query)
                temp  = fro.select()
                code = temp[0]
                message = temp[1]
                if code in [300] :
                     # respective erros with message provided 
                     return (code , message)
        
                if code == 101:
                     # error with data type of coulmns in table schema definition 
                     return (code , message )                  