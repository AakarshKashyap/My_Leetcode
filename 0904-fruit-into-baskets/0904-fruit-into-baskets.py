class Solution(object):
    def totalFruit(self, fruits):
        left = 0
        basket = {}
        max_len = 0
        for right in range(len(fruits)):
            fruit = fruits[right]
            basket[fruit] = basket.get(fruit, 0)+1
            while len(basket) > 2:
                basket[fruits[left]] -= 1
                if basket[fruits[left]] == 0:
                    del basket[fruits[left]]
                left += 1
            length = right - left + 1
            max_len = max(max_len, length)
        return max_len

       
        