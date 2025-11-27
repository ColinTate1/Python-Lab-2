from collections import deque


class Queue(object):
    def __init__(self, initial_values, max_size=None):
        self.queue = deque(initial_values)
        self.max_size = max_size
        self.size = len(initial_values)

    def push(self, value):
        if self.max_size:
            if self.size < self.max_size:
                self.queue.append(value)
                self.size += 1
            else:
                raise ValueError('Queue is full!')
        else:
            self.queue.append(value)
            self.size += 1

    def top(self):
        if self.is_empty():
            return None
        return self.queue[0]

    def pop(self):
        if self.size > 0:
            if self.queue.popleft():
                self.size -= 1
                return True
        return False

    def is_empty(self):
        if self.size == 0:
            return True
        return False

    def __len__(self):
        return self.size

    def __str__(self):
        return f'{self.queue}'


queue = Queue(['Steve', 'Jane', 'Joe'], 6)
print(len(queue))
print()

queue.push('Alice')
queue.push('Bob')
queue.push('James')

print(queue)
print(len(queue))
print()

print(queue.top())
queue.pop()
print(queue)
queue.push('Mallory')
print(queue)
print(queue.top())
print()

print(queue)

while len(queue) > 0:
    queue.pop()
