from typing import List

class Solution:
    def kidsWithCandies(self, candies: List[int], extraCandies: int) -> List[bool]:
        # Etape 1: on calcule le maximum
        # Etape 2: pour chaque element du tableau candies,
            # si en ajoutant le nombre on obtient un nombre plus grand que le maximum du tableau
            # alors on remplit l'autre tableau a la valeur true
            # sinon on le met a false
        result = []
        maxi = max(candies)
        for candie in candies:
            tmp = candie + extraCandies
            if tmp >= maxi:
                result.append(True)
            else:
                result.append(False)
        return result

main = Solution()
result = main.kidsWithCandies([2,3,5,1,3], 3)
print(result)