from auth.registration import active_user
from core.db_settings import execute_query


def create_new_group():
    user_id = active_user["id"]
    name: str = input(f'Group name: ')
    password: str = input(f'Group password: ')
    query: str = 'INSERT INTO groups (owner,name,password) VALUES (%s,%s,%s)'
    params: tuple[str, str, str] = (user_id, name, password)
    if execute_query(query=query, params=params):
        print(f'Group created ')
    else:
        print(f'Something went wrong,try again later')


def show_my_groups():
    user_id = active_user["id"]
    query: str = '''
    SELECT * FROM groups 
    WHERE owner=%s
    ORDER BY id DESC 
    LIMIT 10
    '''
    params: tuple[str] = (user_id)
    my_groups = execute_query(query=query, params=params, fetch='all')
    if my_groups:
        for item in my_groups:
            print(f"ID: {item['id']}  group name: {item['name']} password: {item['password']}")
    else:
        print(f'no groups')


def join_group():
    pass
