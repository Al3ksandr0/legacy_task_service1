import datetime
import json
import os
import smtplib
from email.mime.text import MIMEText

TASKS = []  # Глобальний стан! Code Smell: Global State
USERS = {}
LOG_FILE = 'log.txt'  # Hardcoded path


def process(t, u, act, p=None):
    """Process task"""
    if act == 1:
        if t is None or t == '' or len(t) == 0:  # Дублювання логіки
            print('error: no title')  # print замість logging
            return None
        if len(t) > 100:
            print('error: title too long')
            return None
        if p is None:
            p = 3  # Magic Number
        task = {
            'id': len(TASKS) + 1,
            'title': t,
            'status': 0,
            'priority': p,
            'user': u,
            'created': str(datetime.datetime.now())
        }
        TASKS.append(task)

        f = open(LOG_FILE, 'a')  # Resource Leak
        f.write(str(datetime.datetime.now()) + ': created task ' + t + '\n')

        try:
            msg = MIMEText('New task: ' + t)
            msg['Subject'] = 'Task created'
            msg['From'] = 'noreply@tms.com'
            msg['To'] = u
            s = smtplib.SMTP('localhost')
            s.send_message(msg)
            s.quit()
        except:
            pass  # Bare except
        return task

    elif act == 2:
        for task in TASKS:
            if task['id'] == t:
                task['user'] = u
                task['status'] = 1
                f = open(LOG_FILE, 'a')
                f.write(str(datetime.datetime.now()) + ': assigned\n')
                return task
        return None

    elif act == 3:
        for task in TASKS:
            if task['id'] == t:
                if task['status'] != 1:
                    return False
                task['status'] = 2
                f = open(LOG_FILE, 'a')
                f.write(str(datetime.datetime.now()) + ': completed\n')
                return task
    return None
