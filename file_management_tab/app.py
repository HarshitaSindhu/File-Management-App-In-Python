import os
def create_file(filename):
      try:
          with open(filename,'x') as f  :
               print(f"file name {filename} : created successfully")
      except FileExistsError:
          print(f"file name {filename} already exists")
      except Exception as e:
          print('an error occured')

def view_all():
    files=os.listdir()
    if not files:
        print("no files found")
    else:
        print("files in directory")
        for file in files:
            print(file)

def delete_file(filename):
    try:
        os.remove(filename)
        print(f"{filename}file deleted")
    except FileNotFoundError:
        print(f"{filename}file does not exist")
    except Exception as e:
        print('an error occured')



def read_file(filename):
    try:
        with open('sample.txt','r') as f :
            content = f.read()
            print(f"content of file {filename} : \n{content}")
    except FileNotFoundError:
        print(f"file {filename} does not exist")
    except Exception as e:
        print('an error occured')


def edit_file(filename):
    try:
        with open('sample.txt','a') as f :
            content=input("enter new content")
            f.write(content  + "\n")
            print(f"file {filename} edited successfully")
    except FileNotFoundError:
        print(f"file {filename} does not exist")
    except Exception as e:
        print('an error occured')



def main():
    while True:
        print("welcome to my app :\n FILE MANAGEMENT APP")
        print("1. create file")
        print("2. view all")
        print("3. delete file")
        print("4. read file")
        print("5. edit file")
        print("6. exit")


        choice = input("enter your choice : ")
        if choice == "1":
            file_name = input("enter file name : ")
            create_file(file_name)
        elif choice == "2":
            view_all()
        elif choice == "3":
            file_name = input("enter file name : ")
            delete_file(file_name)
        elif choice == "4":
            file_name = input("enter file name : ")
            read_file(file_name)
        elif choice == "5":
            file_name = input("enter file name : ")
            edit_file(file_name)
        elif choice == "6":
            print("bye")
            break
        else:
            print("please enter a valid choice")

if __name__ == '__main__':
    main()