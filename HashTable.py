# Create Hash Map class

class HashMap:
    # O(1)
    # create hash table with 20 empty buckets
    # this uses separate chaining, where each index can store multiple key-value pairs to prevent collisions
    # with this method, a linked list of objects hash to each space in the table and two keys are
    # included in the list if they hash to the same space
    def __init__(self, initial_capacity=20):
        # initialize empty array or table
        self.table = []
        # loop through table and append key-value pairs
        for i in range(initial_capacity):
            self.table.append([])

    # O(N)
    # add key-value pair to table or update if already present
    def insert(self, key, item):
        # use modulo to ensure a valid index of 0-19
        bucket = self.table[hash(key) % len(self.table)]
        # loop through key-value pairs
        # enumerate accesses the index and item simultaneously
        for i, (k, v) in enumerate(bucket):
            # if there is a match, overwrite the pair and prevent duplicate keys
            if k == key:
                bucket[i] = (key, item)
                return True
        # if not found, add to end of bucket
        bucket.append((key, item))
        return True

    # O(N)
    # find and return value of key
    def lookup(self, key):
        # find valid index
        bucket = self.table[hash(key) % len(self.table)]
        # loops through key-value pairs and returns value if found
        for k, v in bucket:
            if k == key:
                return v
        return None

    # O(N)
    # remove key-value pair(s)
    def remove(self, key):
        # find valid index
        bucket = self.table[hash(key) % len(self.table)]
        for pair in bucket:
            k, v = pair
            # return true and remove if found and false if not
            if k == key:
                bucket.remove(pair)
                return True
        return False
