from abc import ABC, abstractmethod


class Post(ABC):
    @abstractmethod
    def getTitle(self):
        pass

    @abstractmethod
    def getText(self):
        pass


class Link(Post):
    def __init__(self, title, url):
        self.title = title
        self.url = url

    def getTitle(self):
        return self.title

    def getText(self):
        return self.url


class Comment(Post):
    def __init__(self, title, comment, user):
        self.title = title
        if len(comment) > 500:
            raise ValueError('Comment too long.')
        self.comment = comment
        self.user = user

    def getTitle(self):
        return self.title

    def getText(self):
        return self.comment

    def getUser(self):
        return self.user


class Article(Post):
    def __init__(self, title, body):
        self.title = title
        self.body = body

    def getTitle(self):
        return self.title

    def getText(self):
        return self.body


post = []
a = Link('Link title', 'http://example.com/link.html')
post.append(a)
print(a.getText())
print()

b = Comment('Comment title', 'comment', 'Steve')
c = Article('Article title', 'Article text')
post.append(b)
post.append(c)

for p in post:
    print(p.getTitle(), " - ", p.getText())
