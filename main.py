import re

class Trie:
    # current val
    # array of subsequent Tries
    # word ending boolean flag

    def __init__(self, val, word = False):
        self.val:str = val
        self.word:bool = word

        self.next = {} # letter -> Trie object

def main():
    """
    for each line in word file
        extract current line
        if line.strip is less than 3 chars, continue
        else
            start from root trie
            cur = root
            for char in line.strip
                keep doing cur.next
                create Trie if doesn't exist
            mark last letter as word = True
    """
    root = Trie("")

    try:
        with open("wordlist.txt", "r") as file:
            for line in file:
                stripped = line.strip().upper()
                if len(stripped) < 3:
                    continue
                cur = root
                index = 0
                for char in stripped:
                    if char in cur.next:
                        cur = cur.next[char]
                    else:
                        cur.next[char] = Trie(char)
                        cur = cur.next[char]
                    index += 1
                    if index == len(stripped): # off by one?
                        # mark as word
                        cur.word = True

    except Exception:
        pass

    # test of trie init
    # request = ""
    # cur = root
    # while request != "exit":
    #     options = ""
    #     for option in cur.next:
    #         options += f" {option}"

    #     print(f"Options: [{options}]")
        
    #     request = str(input("next letter > "))
    #     if request == "exit":
    #         break

    #     if request == "reset":
    #         cur = root
    #         continue
        

    #     if request not in cur.next:
    #         print("not an option.")
    #     else:
    #         cur = cur.next[request]

    number_mapping = {
        '2': ['A','B','C'],
        '3': ['D','E','F'],
        '4': ['G','H','I'],
        '5': ['J','K','L'],
        '6': ['M','N','O'],
        '7': ['P','Q','R','S'],
        '8': ['T','U','V'],
        '9': ['W','X','Y','Z'],
    }

    request = ""
    while request != "0":
        request = re.sub('[^0-9]','', str(input("input 10 digit phone number with no chars. > ")))
        if request == "0":
            break

        # generate combinations
        if not request:
            print("No digits detected, try again.")
            continue

        matches = []
        seen = set()

        def format_number_with_word(number_str: str, start_index: int, end_index: int, word: str) -> str:
            chars = list(number_str)
            chars[start_index:end_index] = list(word)
            full = ''.join(chars)
            if len(full) <= 3:
                return full
            if len(full) <= 6:
                return f"({full[:3]}) {full[3:]}"
            return f"({full[:3]}) {full[3:6]}-{full[6:]}"

        def dfs(index, node, current, start_index):
            if node.word:
                key = (start_index, index, current)
                if key not in seen:
                    seen.add(key)
                    matches.append(key)
            if index == len(request):
                return

            digit = request[index]
            if digit not in number_mapping:
                return

            for letter in number_mapping[digit]:
                child = node.next.get(letter)
                if child:
                    dfs(index + 1, child, current + letter, start_index)

        for start_index in range(len(request)):
            dfs(start_index, root, "", start_index)

        if matches:
            formatted_matches = [
                (format_number_with_word(request, start_index, end_index, word), end_index - start_index, start_index)
                for start_index, end_index, word in matches
            ]
            formatted_matches.sort(key=lambda item: (-item[1], item[2]))
            for formatted, _, _ in formatted_matches:
                print(formatted)
        else:
            print("No matching words found.")




if __name__ == "__main__":
    main()
