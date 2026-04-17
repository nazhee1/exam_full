def current_user_role(request):
    user = request.user
    if not user.is_authenticated:
        role = 'guest'
    elif user.is_superuser:
        role = 'admin'
    elif user.groups.filter(name='Менеджеры').exists():
        role = 'manager'
    elif user.groups.filter(name='Клиенты').exists():
        role = 'client'
    else:
        role = 'guest'
    return {'current_user_role': role}
