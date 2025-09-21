from copy import deepcopy

class FlatIterator:

    def __init__(self, list_of_list):
        self.list_of_list = list_of_list
        self.list_copy = deepcopy(self.list_of_list.copy())
        self.check = True

    def __iter__(self):
        return self

    def __next__(self):
        self.check = True
        item = None
        list_ = self.list_copy
        
        while self.check:
            
            if isinstance(list_[0], list):
                
                if len(list_[0]) == 0:
                    list_.pop(0)
                    
                    if len(list_) == 0:
                        
                        if len(self.list_copy) == 0:
                            raise StopIteration
                        else:
                            list_ = self.list_copy
                                        
                else:
                    list_ = list_[0]
                
            else:
                item = list_.pop(0)
                self.check = False

        return item


def test_3():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            FlatIterator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(FlatIterator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']


if __name__ == '__main__':
    test_3()