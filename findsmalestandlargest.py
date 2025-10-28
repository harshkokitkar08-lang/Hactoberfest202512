T = int(input())

for _ in range(T):

    N = input().strip()

    digits = [int(d) for d in N]

    smallest = min(digits)
    largest = max(digits)
  
    print(smallest, largest)
