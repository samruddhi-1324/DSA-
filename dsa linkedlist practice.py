class Node:
    def __init__(self,pid,name,quantity,price):
        self.pi=pid
        self.name=name
        self.quantity=quantity
        self.price=price
        self.next=None


    class Supermarket:
        def __init__(self):
            self.head=None 

    def add_products(self,pid,name,quantity,price):
        new_node=Node(pid,name,quantity,price)

        if self.head is None:
           self.head=new_node
           return 
        temp=temp.next

        while temp.next is not None:
           temp=temp.next

        temp.next=new_node
        print("node added successfully!!")

    def search_products(self,pid):
        temp=self.head
        
        while temp is not None:
            if temp.pid==pid:
                print("product found")
                print(temp.pid,temp.name.temp.quantity,temp.price)
                return temp
            temp=temp.next

        print("product not found")
        return None
    
    def update_quantity(self,pid,quantity):
        temp=self.head

        while temp is not None:
           if temp.pid==pid:
              temp.quantity=quantity
              print("product quantity updated")
              return temp
           temp=temp.next
        print("product not found")

    def delete_product(self,pid):
        temp=self.head 
        prev=None

        while temp is not None:
            if temp.pid==pid:
                if prev is None:
                    self.head=temp.next
                else:
                    prev.next=temp.next
                print("product deleted successfully")
                return

            prev=temp
            temp=temp.next
            print("product not found")

    def display_products(self):
        temp=self.head

        if temp is None:
            print("no products available")
            return
        while temp is not None:
            print("ID: ",temp.id)
            print("Name: ",temp.name)
            print("Price: ",temp.price)
            print("Quantity: ",temp.quantity)

            temp=temp.next

    def highest_price(self):
        if self.head is None:
            print("no products available")
            return

        temp=self.head
        highest=self.head

        while self.head is not None:
            if temp.price>highest.price:
                highest=temp
            temp=temp.next

        print("highest price product")
        print(highest.pid,highest.name,highest.price,highest.quantity)

    def low_quantity(self,limit):
        temp=self.head

        while temp is not None:
            if temp.quantity<limit:
                print(temp.pid,temp.name,temp.price,temp.quantity)
            temp=temp.next

s=Supermarket()

while True:
    print("Supermarket menu")
    print("1.Add products")
    print("2.Search products")
    print("3.Update products")
    print("4.Delete products")
    print("5.Display products")
    print("6.Highest quantity products")
    print("7.Product below low quantity")
    print("8.Exit")

    choice=int(input("enter your choice: "))

    if choice==1:
        pid=int(input("Enter the product id: ",pid))
        pname=(input("Enter product name:",))
        quantity=(input("Enter product quantity"))
        price=int(input("Enter product price:"))

        s.add(pid,pname,quantity,price)

    elif choice==2:
        pid=int(input("enter product id"))
        s.search(pid)

    elif choice==3:
            pid=int(input("enter product id"))
            quantity=int(input("enter new quantity"))
            s.update(pid,quantity)

    elif choice==4:
            pid=int(input("enter product id"))
            s.delete(pid)

    elif choice==5:
                s.display_products()

    elif choice==6:
            s.highest_price()

    elif choice==7:
                s.low_quantity()

    elif choice==8:
            print("program ended")
            break
    else:
         print("invalid choice")
                    

    




          

    


        


        
          


        

