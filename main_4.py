import types
from copy import deepcopy


def flat_generator(list_of_lists):
    list_copy = deepcopy(list_of_lists)
    list_ = list_copy
    
    while len(list_copy) > 0:
        
        if isinstance(list_[0], list):
                
                if len(list_[0]) == 0:
                    list_.pop(0)
                    
                    if len(list_) == 0:
                        list_ = list_copy
                                        
                else:
                    list_ = list_[0]
                    
        else:
            item = list_.pop(0)
            if len(list_) == 0:
                list_ = list_copy
            yield item

def test_4():

    list_of_lists_2 = [
        [['a'], ['b', 'c']],
        ['d', 'e', [['f'], 'h'], False],
        [1, 2, None, [[[[['!']]]]], []]
    ]

    for flat_iterator_item, check_item in zip(
            flat_generator(list_of_lists_2),
            ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']
    ):

        assert flat_iterator_item == check_item

    assert list(flat_generator(list_of_lists_2)) == ['a', 'b', 'c', 'd', 'e', 'f', 'h', False, 1, 2, None, '!']

    assert isinstance(flat_generator(list_of_lists_2), types.GeneratorType)


if __name__ == '__main__':
    test_4()