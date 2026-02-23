import json
class PENCIL_Database:
    def ___init__(self): # this initalizes the cli to get it started for further oprstions 
        pass

    def start_engine(self):
            from authenticator import authenticator
            from query_proccessor import QueryProcessor 
            flag_1 = authenticator.authenticate()
            if type(flag_1) == list:
                # a way you can run a loop for running a cli
                name  = flag_1[1]
                exit = 0
                while not exit:
                      query = input(f"[PENCIL_DB@{name}] ---->")
                      if (query == "exit"):
                            exit = 1
                      elif (query != "exit"):
                             code ,  message = QueryProcessor(query).query_validator()
                             print(f"[OP_CODE {code}] {message}")
            elif flag_1 ==  0:
                    return
            else:
                  print("ENGINE STOPPED !")
d = PENCIL_Database().start_engine()