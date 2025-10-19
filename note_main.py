from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QMessageBox, QInputDialog, QWidget, QLabel, QPushButton, QApplication, QHBoxLayout, QVBoxLayout, QTextEdit, QListWidget, QLineEdit
import json

listt = list()
count = 0

def error(text):
    problem = QMessageBox()
    problem.setText(text)
    problem.exec_()

def wrongname(n):
    wname = QMessageBox()
    if n == '':
        wname.setText('заполните поле        ')
    elif len(n) > 55:
        wname.setText('название содержит слишком много символов        ')
    wname.exec_()

def show_results2():
    name = noteList.selectedItems()[0].text()
    for i in listt:
        if name in i:
            txt_field.setText(i[1])
            tag_txt.clear()
            tag_txt.addItems(i[2])

def show_results():
    name = noteList.selectedItems()[0].text()
    txt_field.setText(add[name]['текст'])
    tag_txt.clear()
    tag_txt.addItems(add[name]['теги'])

def add_note2():
    name2, ok = QInputDialog.getText(window, 'Добавьте заметку', 'Введите название заметки')
    if ok:
        note = [name2, '', []]
        filename = str(len(listt))+'.txt'
        listt.append(note)
        noteList.addItem(note[0])
        with open(filename, 'w', encoding = 'utf-8') as file:
            file.write(note[0]+'\n')

def add_note():
    name2, ok = QInputDialog.getText(window, 'Добавьте заметку', 'Введите название заметки')
    if ok:
        if name2 == '' or len(name2) > 55:
            wrongname(name2)
        else:
            noteList.addItem(name2)
            add[name2] = template

def jsn():
    with open('notes_data.json', 'w', encoding = 'utf-8') as file:
        json.dump(add, file, ensure_ascii=False)

def add_tag():
    try:
        name = noteList.selectedItems()[0].text()
        a = writeTag.text()
        if a not in add[name]['теги']:
            add[name]['теги'].append(a)
            jsn()
            tag_txt.addItem(a)
            writeTag.clear()
    except:
        error('тег не выбран        ')

def save_note2():
    try:
        counter = 0
        name = noteList.selectedItems()[0].text()
        txt = txt_field.toPlainText()
        for i in listt:
            if i[0] == name:
                i[1] = txt
                with open(str(counter)+'.txt', 'w', encoding = 'utf-8') as file:
                    file.write(i[0]+'\n')
                    file.write(i[1]+'\n')
                    for g in i[2]:
                        file.write(g+'/')
            else:
                counter += 1
    except:
        error('элемент не выбран        ')

def save_note():
    try:
        name = noteList.selectedItems()[0].text()
        add[name]['текст'] = txt_field.toPlainText()
        jsn()
    except:
        error('элемент не выбран        ')

def del_note2():
    name = noteList.selectedItems()[0].text()
    for i in listt:
        if i[0] == name:
            listt.remove(i)
        noteList.clear()
        noteList.addItems(i[0])
            #with open(i, 'w', encoding = 'utf-8') as file:
                #file.write(i[0]+'\n')

def del_note():
    try:
        name = noteList.selectedItems()[0].text()
        del add[name]
        tag_txt.clear()
        noteList.clear()
        noteList.addItems(add)
        jsn()
    except:
        error('элемент не выбран        ')

def del_tag():
    try:
        nametag = tag_txt.selectedItems()[0].text()
        name = noteList.selectedItems()[0].text()
        add[name]['теги'].remove(nametag)
        jsn()
        tag_txt.clear()
        tag_txt.addItems(add[name]['теги'])
    except:
        error('элемент не выбран        ')

def search_tag():
    if find_button.text() == 'Искать заметки по тегу':
        find_list = []
        tn = writeTag.text()
        for i in add:
            if tn in add[i]['теги']:
                find_list.append(i)
        noteList.clear()
        noteList.addItems(find_list)
        find_button.setText('Cбросить поиск')
    else:
        find_button.setText('Искать заметки по тегу')
        noteList.clear()
        noteList.addItems(add)

template = {
     'текст': '', 
     'теги': [],
}

app = QApplication([])
window = QWidget() #создание окна
window.resize(720, 560)
window.setWindowTitle('Умные заметки')

#создаем левый layout

loLeft = QVBoxLayout()
txt_field = QTextEdit()
loLeft.addWidget(txt_field)

#создаем правый Layout

loRight = QVBoxLayout()

#создаем верхнюю часть

boxTop = QVBoxLayout()

name = QLabel('Список заметок')
textList = QHBoxLayout()
textList.addWidget(name)

#создаем поле для заметок

noteList = QListWidget()
noteList_lo = QHBoxLayout()
noteList_lo.addWidget(noteList)

#создаем две кнопки верхней части

createButton = QPushButton('Создать заметку')
deleteButton = QPushButton('Удалить заметку')
button_lo = QHBoxLayout()
button_lo.addWidget(createButton)
button_lo.addWidget(deleteButton)

#создаем одну кнопку чуть ниже

save_button = QPushButton('Сохранить заметку')
button2_lo = QHBoxLayout()
button2_lo.addWidget(save_button)

#собираем верхний layout

boxTop.addLayout(textList)
boxTop.addLayout(noteList_lo)
boxTop.addLayout(button_lo)
boxTop.addLayout(button2_lo)



#создаем нижнюю часть

boxDown = QVBoxLayout()

#добавляем подпись в нижней части

tag = QLabel('Список тегов')
tagList = QHBoxLayout()
tagList.addWidget(tag)

#делаем список тегов

tag_txt = QListWidget()
noteTag_lo = QHBoxLayout()
noteTag_lo.addWidget(tag_txt)

#создаем поле для ввода тегов

writeTag = QLineEdit()
written_lo = QHBoxLayout()
writeTag.setPlaceholderText('Введите тег...')
written_lo.addWidget(writeTag)

#добавляем две кнопки

addButton = QPushButton('Добавить к заметке')
discButton = QPushButton('Открепить от заметки')
button3_lo = QHBoxLayout()
button3_lo.addWidget(addButton)
button3_lo.addWidget(discButton)

#добавляем ещё одну кнопку

find_button = QPushButton('Искать заметки по тегу')
button4_lo = QHBoxLayout()
button4_lo.addWidget(find_button)

#собираем нижний layout

boxDown.addLayout(tagList)
boxDown.addLayout(noteTag_lo)
boxDown.addLayout(written_lo)
boxDown.addLayout(button3_lo)
boxDown.addLayout(button4_lo)

#соединяем верхнюю и нижнюю часть в один layout справа

loRight.addLayout(boxTop)
loRight.addLayout(boxDown)

#совмещаем левый и правый layout в главном

mainLo = QHBoxLayout()
mainLo.addLayout(loLeft)
mainLo.addLayout(loRight)

window.setLayout(mainLo)

# :)

# notes = {'ляляляляляля': {
#     'текст': 'какой-то текст', 
#     'теги': ['какой-то [] тегов', 'какой-то другой список тегов'],
# }, 'заметка': {'текст': 'какой-то совершенно новый текст',
#     'теги': ['тег первый заметки', 'второй тег этой же заметки']
# }}

# with open('notes_data.json', 'w', encoding = 'utf-8') as file:
#     json.dump(notes, file, ensure_ascii=False)

#noteList.addItems(add)

while True:
    name = str(count)+'.txt'
    try:
        with open(name, 'r', encoding = 'utf-8') as file:
            data = file.readlines()
            note = list()
            note.append(data[0])
            if len(data) >= 2:
                note.append(data[1])
            else:
                note.append('')
            if len(data) == 3:
                note.append(data[2].split('/'))
            else:
                note.append([])
            listt.append(note)
            count += 1
            noteList.addItem(data[0])
    except IOError:
        break

noteList.itemClicked.connect(show_results2)
createButton.clicked.connect(add_note2)
save_button.clicked.connect(save_note2)
deleteButton.clicked.connect(del_note)
addButton.clicked.connect(add_tag)
discButton.clicked.connect(del_tag)
find_button.clicked.connect(search_tag)
window.show()
app.exec_()