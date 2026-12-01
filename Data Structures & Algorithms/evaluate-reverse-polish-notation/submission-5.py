class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        nums = []
        operators = {"+", "-", "/", "*"}

        for token in tokens:

            #if operator
            if token in operators:

                a, b = nums.pop(), nums.pop()

                if token == "+":
                    nums.append(a+b)

                if token == "-":
                    nums.append(b-a)

                if token == "/":
                    nums.append(int(b/a))

                if token == "*":
                    nums.append(a*b)

            else:
                nums.append(int(token))

        return nums[0]