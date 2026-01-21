dict1 = {'pice':'portion of an object or mateial, produced by cutting',
'patch' : 'a place of an cloth or other material used to mend or stregnthen a torn or weak point',
'visit' : 'go to see and spend time with someone',
'small' : 'less than normal',
'with' : 'having or processing'
}

keys = list(dict1.keys())
values = list(dict1.values())
lens = [len(x) for x in values]

max_len = max(lens)
min_len = min(lens)

max_index = lens.index(max_len)
min_index = lens.index(min_len)

print('max=',keys[max_index],values[max_index])
print('min=',keys[min_index],values[min_index])