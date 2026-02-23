class authenticator:
    
    def __init__(self):
        pass
    @staticmethod
    def authenticate():
        try :
                    pass_ = None
                    with open("accounts.json" , "r") as f:
                        import json 
                        data  = json.load(f)
                        if (int(data["auto_login"] ) == 1):
                              print(""""
        WELCOME TO PENICL-DB A DATABSE ENGINE WHICH WORKS ON NUMY, PANDAS AND OTHER STD. LIBS 
        TO PEROFRM DATABASE , DATA HANDLING FUNCTION , MAINLY WORKING WITH THE CSV AND THE JSON FILES:
                      AUTO LOGIN DETECTED ! ACCESS GRANTED !""")
                              return [1 , data["name"] ]
                        if data:
                            password = str(input(
                    
        """
        WELCOME TO PENICL-DB A DATABSE ENGINE WHICH WORKS ON NUMY, PANDAS AND OTHER STD. LIBS 
        TO PEROFRM DATABASE , DATA HANDLING FUNCTION , MAINLY WORKING WITH THE CSV AND THE JSON FILES:

        (pencil-db) >> ENTER PASSWORD TO PROCEED :


        """)
                        )
                        if (password == data["password"] ):
                            print(f"\nACCESS GRANTED !!\n")
                            
                        elif (password != data["password"] ):
                                print("\nACCESS DENIED !!\n")
                                return 0
                    return [1 , data["name"] ]
        except Exception as e:
                    print(f"""
        WELCOME TO PENICL-DB A DATABSE ENGINE WHICH WORKS ON NUMY, PANDAS AND OTHER STD. LIBS 
        TO PEROFRM DATABASE , DATA HANDLING FUNCTION , MAINLY WORKING WITH THE CSV AND THE JSON FILES:
                        
                ERROR ! [UNABLE TO READ ACCOUNT DATA FROM the storage ]
                details : {e}
        """)
                    return 404
                