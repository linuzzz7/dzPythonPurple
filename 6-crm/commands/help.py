"""Модуль вывода помощи пользователю"""
def help_command():
    print("""Доступные команды:

    add --title "Название" --amount 999.99 --email user@example.com [--due YYYY-MM-DD] [--tags tag1,tag2]
        → Создать новый заказ (title, amount, email — обязательны)

    list [--overdue] [--tag=work] [--limit=10]
        → Показать заказы
          • --overdue      — только просроченные
          • --tag=tag      — только с указанным тегом
          • --limit=N      — вывести не больше N заказов

    remove --id 5
        → Удалить заказ по ID

    edit --id 5 [--title "..."] [--amount 123.45] [--email ...] [--due YYYY-MM-DD]
        → Изменить только указанные поля заказа

    tags --id 5 [--add tag1,tag2] [--remove oldtag]
        → Добавить или удалить теги (можно несколько через запятую)

    status --id 5 paid    (или new | done | canceled | in_progress)
        → Изменить статус заказа

    help    → Показать эту справку
    exit    → Выйти (данные сохраняются автоматически)
    """)