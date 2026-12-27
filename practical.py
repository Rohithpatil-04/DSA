class book:
    def __init__(self,book_id,b_name,author_name):
        self.book_id = book_id
        self.b_name = b_name
        self.author_name = author_name


# class member:
#     def __init__(self,m_id ,m_name):
#         self.memberid =m_id
#         self.member_name = m_name



# m1=member(10,"ravi")
# print("memberid",m_id)
# print("membername",m_name)


# b1=book(1,"python","ashwini")

# print("bookid",b1.book_id)
# print("bookname",b1.b_name)
# print("author",b1.author_name)


# b1=book(1,"python","ashwini")
# m1=member(10,"ravi")


# print("bookid",b1.book_id)

# print("memberid", m1.memberid)


class library:
    def __init__(self):
        self.books=[]


    def add_book(self,book):
        self.books.append(book)

    def issue_book(self,book_id):
        for book in self.books:
            if book.book_id == book_id:
                if book.available :
                    book.available = False
                    print("book issued suceesfully")
                else:
                    print("book already issued")

                return 

    def return_book(self,book_id):
        for book in self.books:
            if book.book_id ==book_id:
                if book.available:
                    book.available = True
                    print("book returned sucessfully")

                else:
                    print("book was not issued")

                return 

        print("book was not found")



        b1 = self.books(101, "Python")

lib = library()
lib.add_book(b1)

lib.issue_book(101)
lib.return_book(101)

#     def display_book(self):
#         for book in self.books:
#             print(book.book_id, book.b_name,book.author_name)


# b1=book(2,"java","virat")
# b2=book(3,"cplus","dhoni")


# lib=library()


# lib.add_book(b1)

# lib.add_book(b2)


# lib.display_book()

    