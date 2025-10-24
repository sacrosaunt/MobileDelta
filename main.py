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
                stripped = line.strip()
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
    request = ""
    cur = root
    while request != "exit":
        options = ""
        for option in cur.next:
            options += f" {option}"

        print(f"Options: [{options}]")
        
        request = str(input("next letter > "))
        if request == "exit":
            break

        if request == "reset":
            cur = root
            continue
        
        
        if request not in cur.next:
            print("not an option.")
        else:
            cur = cur.next[request]
        




if __name__ == "__main__":
    main()