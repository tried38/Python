filename = 'cats.txt'
def count_words(filename):
    try:
        with open(filename) as f_obj:
            contents = f_obj.read()
    except FileNotFoundError:
        pass
    else:
        words = contents.split()
        num_words = len(words)
        print('Quantity of words', num_words)
filenames = ['cats.txt', 'dogs.txt', 'animal.txt']
for filename in filenames:
    count_words(filename)