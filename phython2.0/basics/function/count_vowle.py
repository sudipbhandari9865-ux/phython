#count number of vowels in a word


def count_vowel(text):
    v_count = 0
    c_count = 0
    for ch in text.lower():
        if ch in "aeiou":
            v_count +=1

            if not ch in "aeiou":
                c_count+=1


            return v_count , c_count
        

        print(count_vowel("heloo word"))