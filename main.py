logs = {'2026-11-27 19:42:11': 'INFO User logged in',
'2026-11-27 19:43:02' : 'ERROR Failed to connect',
'2026-11-27 19:43:15' : 'WARNING Suspicious activity',
'2026-11-27 19:44:01': 'INFO Connection restored'}
visov = input('Введите лог: ')
posk = input('Значение')
tatal = len(logs)
info = 0
warniing = 0
error = 0
for date, ivent in logs.items():
    if 'INFO' in ivent:
       info += 1

    if 'WARNING' in ivent:
       warniing += 1

    if 'ERROR' in ivent:
        error += 1

def erro():
    for date, ivent in logs.items():
        if 'ERROR' in ivent:
            print(date, ivent)

def warnind():
    for date, ivent in logs.items():
        if 'WARNING' in ivent:
            print(date, ivent)

def inf():
    for date, ivent in logs.items():
        if 'INFO' in ivent:
            print(date, ivent)  

def poisk():
    for date, ivent in logs.items():
        if posk in ivent.lower():
            print(date, ivent)
if visov == 'ERROR':
    erro()
elif visov == 'WARNING':
    warnind()
elif visov == 'INFO':
    inf()
else:
    print('Неизвестный тип события')
poisk()
print('Total events: ', tatal, 'Info: ', info, 'Warning: ', warniing, 'Error: ', error)