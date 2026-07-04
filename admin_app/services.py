from django.db import connection
from contextlib import closing

def dictfetchall(cursor):
    columns = [col[0] for col in cursor.description]
    return [
        dict(zip(columns, row)) for row in cursor.fetchall()
    ]

def dictfetchone(cursor):
    row = cursor.fetchone()
    if row is None:
        return False
    columns = [col[0] for col in cursor.description]
    return dict(zip(columns, row))


def get_faculty():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM admin_app_faculty")
        faculties = dictfetchall(cursor)
        return faculties

def get_kofedra():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM admin_app_kofedra")
        kofedras = dictfetchall(cursor)
        return kofedras

def get_subject():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM admin_app_subject")
        subjects = dictfetchall(cursor)
        return subjects

def get_teacher():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM admin_app_teacher")
        teachers = dictfetchall(cursor)
        return teachers

def get_group():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM admin_app_group")
        groups = dictfetchall(cursor)
        return groups

def get_student():
    with connection.cursor() as cursor:
        cursor.execute("SELECT * FROM admin_app_student")
        students = dictfetchall(cursor)
        return students