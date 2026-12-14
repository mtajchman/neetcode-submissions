from collections import defaultdict


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # key is "1e, 1a, 1t" and values are the list of strings

        # hashmap/dict to mapp the charCount to list of anagrams
        result = defaultdict(list) # using defaultdict of type being list means we can append to an originally empty list

        for s in strs: 
            count = [0] * 26 #initialize the array to be the length of the alphabet (to count each char a...z)
            
            for letter in s:
                # map a->0 and z->25 by using the ascii values with ord()
                ascii_val = ord(letter) - ord("a") # if we subtract by the ascii of "a" it will put it in the right spot
                count[ascii_val] += 1 

            result[tuple(count)].append(s) # grouping all strings with that count together in the result dict
            # change to a tuple because in python lists cannot be keys
        
        return list(result.values()) # just need to make it a list