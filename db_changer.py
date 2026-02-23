class UseDB:
    def __init__(self, name):
        self.db_name = name
    def use_DB(self):
        try:
            import json , time
            d1 = time.time()
            with open("all_dbs.json", "r") as f:
                data  = json.load(f)
                data["current_db"] = f"{self.db_name}"
                with open("all_dbs.json", "w") as g:
                  json.dump(data , g)
            d2 = time.time()
            return (101 , f"curent_DB chnaged sucessfully in {(d2 - d1 ) *10000} ms")
        except Exception as e:
            return (44 ,f"error occured while changing the active  DB , {e}" )