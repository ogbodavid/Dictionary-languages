from tkinter import Entry, Label, Tk, Button, StringVar
from tkinter import ttk

window = Tk()
window.title('dict 2')
window.geometry('500x250')

def search_word():
    word = entry.get().lower().strip()
    languages = dropdown.get()
    dictionaries = {
        '1.Hausa': hausa_dictionary,
        '2.Igbo': igbo_dictionary,
        '3.Yoruba': yoruba_dictionary,
        '4.Tiv': Tiv_dictionary,
        '5.Nupe': Nupe_dictionary,

    }
    selected_dictionary = dictionaries.get(languages)
    if selected_dictionary is None:
        result.set('not in the dictionary')
    else:
        result.set(selected_dictionary[word])


languages = ['1.Hausa', '2.Igbo', '3.Yoruba', '4.Tiv','5.Nupe']

dropdown = ttk.Combobox(window,
                        values=languages
                        )

dropdown.set('select language: ')
dropdown.pack()

choice = dropdown.get()
print(choice)

languages=['1.Hausa', '2.Igbo', '3.Yoruba', '4.Tiv', '5.Nupe' ]

hausa_dictionary={
        'water':'ruwa',
        'food':'abinci',
        'house':'gida',
        'mother':'uwa',
        'father':'uba',
        'child':'yaro',
        'sun':'rana',
        'night':'dare',
        'fire':'wuta',
        'dog':'kare',
        'cat':'kyanwa',
        'book':'liffat',
        'school':'makaranta',
        'love':'soyayya',
        'friend':'aboki',
        'person':'mutum',
        'money':'kudi',
        'road':'hanya',
        'market':'kasuwa',
        'GOD':'ALLAH'
    }
           

igbo_dictionary={
    'water':'Mmiri',
    'food':'Nri',
    'house':'Ụlọ',
    'mother':'Nne',
    'father':'Nna',
    'child':'Nwa',
    'sun':'Anyanwọ',
    'night':'Abalị',
    'fire':'Ọkụ',
    'dog':'Nkịta',
    'cat':'Nwamba',
    'book':'Akwunkọ',
    'school':'Ụlọ Akwunkọ',
    'love':'Ihụnaya',
    'friend':'Enyi',
    'person':'Mmadu',
    'money':'Ego',
    'road':'Ụzo',
    'market':'Ahia',
    'GOD':'Chuku/Chineke',
}
           
yoruba_dictionary={
    'water':'omi',
    'food':'oúnjẹ',
    'house':'ilé',
    'mother':'iyá',
    'father':'bàbá',
    'child':'ọmọ',
    'sun':'òòrùn',
    'night':'òru',
    'fire':'iná',
    'dog':'ajá',
    'cat':'ológbò',
    'book':'ìwé',
    'school':'ilé-ẹ̀kọ́',
    'love':'ìfẹ́',
    'friend':'ọ̀rẹ́',
    'person':'ènìyàn',
    'money':'owó',
    'road':'ọ̀nà',
    'market':'ọjà',
    'GOD':'Ọlọ́run',

}
           
Tiv_dictionary={
    'water': 'mngerem',
    'food': 'kwaghyan',
    'house': 'ya',
    'mother': 'ngô',
    'father': 'ter',
    'child': 'wanye',
    'sun': 'iyange',
    'night': 'tugh',
    'fire': 'usu',
    'dog': 'iywa',
    'cat': 'kpatema',
    'book': 'rwamabera',
    'school': 'makeranta',
    'love': 'dooshima',
    'friend': 'ikyar',
    'person': 'or',
    'money': 'inyaregh',
    'road': 'gher',
    'market': 'mse',
    'GOD': 'Aondo',
}
            
Nupe_dictionary ={
    'water': 'nuwan',
    'food': 'eyangici',
    'house': 'emi',
    'mother': 'nna',
    'father': 'nda',
    'child': 'dzakan',
    'sun': 'yigidi',
    'night': 'yeshi',
    'fire': 'ena',
    'dog': 'eshigi',
    'cat': 'dangi',
    'book': 'takada',
    'school': 'makanta',
    'love': 'cincin',
    'friend': 'eya',
    'person': 'eza',
    'money': 'ewo',
    'road': 'yeko',
    'market': 'dzuko',
    'GOD': 'soko'
}

entry = Entry(window)
entry.pack()


result = StringVar()
result_label = (
    Label(window, textvariable=result))
result_label.pack()

button = Button(window, text='translate', command=lambda: search_word())
button.pack()


window.mainloop()
        


