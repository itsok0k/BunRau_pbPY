
# python version of pbInfo problem BunRau
# original program: /home/matei/CLionProjects/BunRau_pb

import math
import time


def biggest(main_input, array_length):
    max=2

    for i in range(0, array_length):
        if main_input[i] > max:
            max = main_input[i]
    return max



def exercise_1(main_input, array_length, Max):
    mainTable=[]
    result=2
    for x in range(0, Max+1):
        mainTable.append(x+2)

    #for x in range(0, Max+1):
     #   print(f'[x={x} mainTable[{x}]={mainTable[x]}')

    multiple=0
    try_number=mainTable[0]
    p=0
    sqMax= math.sqrt(Max) + 1

    while try_number <=sqMax:
        multiple=0
        y=2

        while multiple <=Max:
            multiple=try_number*y
            mainTable[multiple-2]=-1 ###
            y=y+1
            multiple = try_number * y

        p=p+1
        while mainTable[p] == -1:
            p=p+1

        try_number=mainTable[p]
    cv=0
    for i in range (0, array_length) :
        if mainTable[(main_input[i]-2)] > result:
            result=mainTable[(main_input[i]-2)]
            cv=cv+1
    return result



def exercise_2(main_input, array_length, MaxNr):
    sum_div=[]
    for x in range(0, MaxNr+1):
        sum_div.append(0)

    for i in range(1, MaxNr+1):
        for j in range(1, MaxNr+1):
            ixj=i*j

            if (ixj>MaxNr):
                break

            if i==j :
                sum_div[ixj]=sum_div[ixj]+i*i

            if j<i:
                sum_div[ixj]=sum_div[ixj]+i*i+j*j

    result=0
    for p in range(0, array_length):
        x=sum_div[main_input[p]]
        sum=0
        while x!=0:
            sum=sum+x%10
            x=int(x/10)

        if sum%2==0:
            result=result+1

    return result



def exercise_3(main_input, array_length, MaxNr):
    sum_div = []
    for x in range(0, MaxNr + 1):
        sum_div.append(0)

    for i in range(1, MaxNr + 1):
        for j in range(1, MaxNr + 1):
            ixj = i * j

            if (ixj > MaxNr):
                break

            if i == j:
                sum_div[ixj] = sum_div[ixj] + i * i

            if j < i:
                sum_div[ixj] = sum_div[ixj] + i * i + j * j

    result = 0
    maxResult=0

    for p in range(0, array_length):
        x=sum_div[main_input[p]]
        sum=0
        while x!=0:
            sum=sum+x%10
            x=int(x/10)

        if sum%2!=0:
            maxResult=maxResult+1
            if maxResult>result:
                result=maxResult

        else:
            if maxResult>result:
                result=maxResult
            maxResult=0

    return result



def main():
    start = time.perf_counter()
    main_input=[]

    MaxNr = 1000000

    file_in="bunrau.in"
    file_out="bunrau.out"

    index_file_lines=0
    with open(file_in, "r") as f:
        for line in f :
            if index_file_lines==0 :
                exercise_number=int(line)
                index_file_lines= index_file_lines+1
                continue

            if index_file_lines==1 :
                array_length=int(line)
                index_file_lines = index_file_lines + 1
                continue

            if index_file_lines==2 :
                for x in line.split():
                    main_input.append(int(x))

    match exercise_number :
        case 1:
            Max = biggest(main_input, array_length)
            result=exercise_1(main_input, array_length, Max)

        case 2:
            result=exercise_2(main_input, array_length, MaxNr)

        case 3:
            result=exercise_3(main_input, array_length, MaxNr)


    with open(file_out, "w") as f:
        f.write(str(result))

    end = time.perf_counter()
    elapsed_ms = (end - start) *1000
    print(f"miliseconds taken: {elapsed_ms:.3f} ms")



if __name__ == '__main__':
    main()


