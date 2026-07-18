class Book1:
  def __init__(self,title,author,is_borrowed):
    self.title = title 
    self.author = author
    self.is_borrowed = is_borrowed
  def borrow(self):
    if self.is_borrowed == False:
      print("You have borrowed the book.")
      self.is_borrowed == True
    else:
      print("Sorry the book is currently borrowed")
  def return_book(self):
    if self.is_borrowed == True:
      print("You have returned the book.")
      self.is_borrowed == True
    else:
      print("The book was already returned")

class Book2:
  def __init__(self,title,author,is_borrowed):
    self.title = title 
    self.author = author
    self.is_borrowed = is_borrowed
  def borrow(self):
    if self.is_borrowed == False:
      print("You have borrowed the book.")
      self.is_borrowed == True
    else:
      print("Sorry the book is currently borrowed")
  def return_book(self):
    if self.is_borrowed == True:
      print("You have returned the book.")
      self.is_borrowed == True
    else:
      print("The book was already returned")

class Book3:
  def __init__(self,title,author,is_borrowed):
    self.title = title 
    self.author = author
    self.is_borrowed = is_borrowed
  def borrow(self):
    if self.is_borrowed == False:
      print("You have borrowed the book.")
      self.is_borrowed == True
    else:
      print("Sorry the book is currently borrowed")
  def return_book(self):
    if self.is_borrowed == True:
      print("You have returned the book.")
      self.is_borrowed == True
    else:
      print("The book was already returned")


ob = Book1("Harry Potter","J.K Rowling",False)
obj = Book2("FNAF 1","Scott Cawthon",False)
object1 = Book3("FNAF: Into the Pits","Scott Cawthon",False)
print("\n")

ob.borrow()
ob.return_book()
print("\n")

obj.borrow()
obj.return_book()
print("\n")

object1.borrow()
object1.return_book()
