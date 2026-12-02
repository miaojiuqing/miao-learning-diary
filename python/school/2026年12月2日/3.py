def update_info(**kwargs):
    print("修改前的信息:", kwargs)
    
    if 'age' in kwargs:
        kwargs['age'] = 26
        
    print("修改后的信息:", kwargs)
    
    return kwargs

update_info(name='Alice', age=25, city='New York')