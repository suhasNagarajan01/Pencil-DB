def tees(read_query):          
            import re 
            read_query = str(read_query).lower()
            pattern = r"select\s+(.*?)\s+from"
            match = re.search(pattern , read_query , re.IGNORECASE).group(1)
            print(match)

#tees("select col1 ,  col2 , col3   from  <table_name> ")
g = "h "
f = g.split(",")
print(f)

            