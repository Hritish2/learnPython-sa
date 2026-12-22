def read_notes():

    try:
        with open ("hello.txt", "r", encoding =" utf-8") as f:
            
            for line in f:
                print(line.strip(), end="")
            

    except FileNotFoundError:
        print("file not found")

read_notes()

   