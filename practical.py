class book:
    def __init__(self,book_id,b_name,author_name):
        self.book_id = book_id
        self.b_name = b_name
        self.author_name = author_name


b1=book(1,"python","ashwini")

print("bookid",b1.book_id)
print("bookname",b1.b_name)
print("author",b1.author_name)