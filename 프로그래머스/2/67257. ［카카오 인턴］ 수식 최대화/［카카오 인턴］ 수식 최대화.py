def solution(expression):
    answer = []
    equation = []
    row = ''
    for i in range(len(expression)):
        if expression[i] == '+':
            equation.append(int(row))
            row = ''
            equation.append('+')
        elif expression[i] == '-':
            equation.append(int(row))
            row = ''
            equation.append('-')
        elif expression[i] == '*':
            equation.append(int(row))
            row = ''
            equation.append('*')
        else:
            row += expression[i]
    equation.append(int(row))
    case = [['+', '-', '*'], ['+', '*', '-'], ['-', '+', '*'], ['-', '*', '+'], ['*', '-', '+'], ['*', '+', '-']]
    for c in range(len(case)):
        first, second, third = case[c][0], case[c][1], case[c][2]
        
        previous_exp = equation[:]
        next_exp = []
        idx = 0
        while idx < len(previous_exp):
            if previous_exp[idx] == first:
                if first == '+':
                    next_exp.append(next_exp.pop() + previous_exp[idx + 1])
                    idx += 2
                if first == '-':
                    next_exp.append(next_exp.pop() - previous_exp[idx + 1])
                    idx += 2
                if first == '*':
                    next_exp.append(next_exp.pop() * previous_exp[idx + 1])
                    idx += 2
            else:
                next_exp.append(previous_exp[idx])
                idx += 1
        
        previous_exp = next_exp[:]
        next_exp = []
        idx = 0
        while idx < len(previous_exp):
            if previous_exp[idx] == second:
                if second == '+':
                    next_exp.append(next_exp.pop() + previous_exp[idx + 1])
                    idx += 2
                if second == '-':
                    next_exp.append(next_exp.pop() - previous_exp[idx + 1])
                    idx += 2
                if second == '*':
                    next_exp.append(next_exp.pop() * previous_exp[idx + 1])
                    idx += 2
            else:
                next_exp.append(previous_exp[idx])
                idx += 1
        
        previous_exp = next_exp[:]
        next_exp = []
        idx = 0
        while idx < len(previous_exp):
            if previous_exp[idx] == third:
                if third == '+':
                    next_exp.append(next_exp.pop() + previous_exp[idx + 1])
                    idx += 2
                if third == '-':
                    next_exp.append(next_exp.pop() - previous_exp[idx + 1])
                    idx += 2
                if third == '*':
                    next_exp.append(next_exp.pop() * previous_exp[idx + 1])
                    idx += 2
            else:
                next_exp.append(previous_exp[idx])
                idx += 1
        answer.append(abs(next_exp[0]))
    return max(answer)