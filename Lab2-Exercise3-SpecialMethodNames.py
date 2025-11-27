from functools import total_ordering


@total_ordering
class Book:

    def __init__(self, title, author, isbn):
        self.title = title
        self.author = author
        self.isbn = isbn

    def __repr__(self):
        return '<{0}.{1} object at {2}> ({3}, {4}, {5})'.format(
            self.__module__, type(self).__name__, hex(id(self)),
            self.title, self.author, self.isbn)

    def __str__(self):
        return f'"{self.title}" by "{self.author}"; ISBN: {self.isbn}'

    def __lt__(self, other):
        return (self.author < other.author) or \
               (self.author == other.author and self.title < other.title)

    def __eq__(self, other):
        return self.author == other.author and self.title == other.title


b = Book('Ulysses', 'Joyce, James', '984926651565')
b2 = Book('Ulysses', 'Joyce, James', '984926651565')
print(b)
print(repr(b))
print('b == b2: {}'.format(b == b2))

d = Book('Price and Prejudice', 'Austen, Jane', 'N/A')
print('d < b: {}'.format(d < b))
