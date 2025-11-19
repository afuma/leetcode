class Solution:

    @staticmethod
    def isPattern(str1, pattern, first, curr_car):
        i = 0
        j = curr_car
        while j < len(pattern) and pattern[j] != first:
            if str1[j] != pattern[i]:
                return False
            i += 1
            j += 1
        return True

    def gcdOfStrings(self, str1: str, str2: str) -> str:  
        # Etape 1: on parcours la premiere chaine tant qu'il y a des caracteres ou que l'on revient a la premiere lettre. (cela definit le pattern)
        # Etape 2: on regarde si la premiere chaine ne contient que le pattern, de meme pour la seconde chaine
        # Etape 3: on retourne la reponse (pattern ou chaine vide)

        if len(str1) > len(str2):
            min_str = str2
            max_str = str1
        else:
            min_str = str1
            max_str = str2
        first = str1[0]
        pattern = first
        i = 1
        while i < len(str1) and str1[i] != first:
            pattern += str1[i]
            i += 1
        i = 0
        j = 0
        if len(pattern) > len(str2):
            return ""
        j = 0
        while j < len(min_str):
            if not Solution.isPattern(min_str, pattern, first, j):
                return ""
            j += len(pattern)
        j = 0
        while j < len(max_str):
            if not Solution.isPattern(max_str, pattern, first, j):
                return ""
            j += len(pattern)
        return pattern