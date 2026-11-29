
languages=['1.Hausa', '2.Igbo', '3.Yoruba', '4.Tiv', '5.Nupe' ]
for language in languages:
    print (language)
dictionary=input('select language(1-5, q to quit): ')

while not dictionary=='q':


        if dictionary=='1':
            word=input('enter a word to translate into hausa: ')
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
            if word in hausa_dictionary:
                print(word,'in hausa is:',hausa_dictionary[word])
            else:
               print (f'{word} is not in the dictionary')

        elif dictionary == '2':
            word = input('enter a word to translate into igbo: ')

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
            if word in igbo_dictionary:
                print(word,'in igbo is:',igbo_dictionary[word])
            else:
               print (f'{word} is not in the dictionary')

        elif dictionary == '3':
            word = input('enter a word to translate into yoruba: ')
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
            if word in yoruba_dictionary:
                print(word,'in yoruba is:',yoruba_dictionary[word])
            else:
                print(f'{word} is not in the dictionary')


        elif dictionary == '4':
            word = input('enter a word to translate into Tiv: ')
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
            if word in Tiv_dictionary:
                print(word,'in Tiv is:',Tiv_dictionary[word])
            
            else:
                print(f'{word} is not in the dictionary')


        elif dictionary =='5':
            word=input ('enter a word to translate into Nupe: ')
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
            if word in Nupe_dictionary:
  
                print (word, 'in Nupe is:', Nupe_dictionary[word])
            else:
                print(f'{word} is not in dictionary')


    
        retry=input('retry?(y/n): ')
        if retry == 'y':
            dictionary = input('select language(1-5, q to quit): ')

        elif retry == 'n':
            print('---THANK YOU FOR USING THE DICTIONARY---')
            break


