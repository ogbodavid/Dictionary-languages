# Dictionary-languages
BHU/26/04/05/0061
elif dictionary == '2':
    word = input('Enter a word to translate into Igbo: ').lower()

    igbo_dictionary = {
        'water': 'Mmiri',
        'food': 'Nri',
        'house': 'Ụlọ',
        'mother': 'Nne',
        'father': 'Nna',
        'child': 'Nwa',
        'sun': 'Anyanwụ',
        'night': 'Abalị',
        'fire': 'Ọkụ',
        'dog': 'Nkịta',
        'cat': 'Nwamba',
        'book': 'Akwụkwọ',
        'school': 'Ụlọ Akwụkwọ',
        'love': 'Ịhụnanya',
        'friend': 'Enyi',
        'person': 'Mmadụ',
        'money': 'Ego',
        'road': 'Ụzọ',
        'market': 'Ahịa',
        'god': 'Chukwu / Chineke'
    }

    if word in igbo_dictionary:
        print(word, 'in Igbo is:', igbo_dictionary[word])
    else:
        print(word, 'is not in the dictionary')

else:
    print("Invalid choice. Please select 1 or 2.")
