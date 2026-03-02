'''Task 10'''

##try:
##    def cem (eded):
##        son_req = eded % 10
##        while eded > 9:
##            eded = eded // 10
##        req_cem = son_req + eded
##        if req_cem ** (1/2) > 3:
##            return True
##        return False
##
##    eded = int(input(' Istenilen eded daxil edin: '))
##    print(cem(eded))
##
##except: print('Number error')



'''Task 11'''
##
##try:
##    def sade ( eded_1, eded_2 ):
##        say = 0
##        for i in range ( 2 , eded_1 + 1 ):
##            if eded_1 % i == 0 and eded_2 % i == 0:
##                say += 1
##        if say == 0:
##            return True
##        return False
##
##    eded_1 = int(input('Eded daxil edin: '))
##    eded_2 = int(input('Eded daxil edin: '))
##
##    print( sade( eded_1, eded_2 ) )
##
##except: print('Number Error')





'''Task 12'''


##try:
##    def sade ( eded ):
##        say = 0
##        for i in range ( 1 , eded + 1 ):
##            if eded % i == 0:
##                say += 1
##        if say == 2:
##            return True
##        return False
##
##    eded = int(input('Eded daxil edin: '))
##    req_say = 0
##    sade_say = 0
##    while eded:
##        if sade ( eded ):
##            sade_say += 1
##        req_say += 1
##        eded = eded // 10
##    if req_say == sade_say:
##        print('Hiper-sade')
##    else:
##        print('Hiper-sade deyil')
##except:
##    print('Number Error')





'''Task 13'''


##def EBOB( eded_1, eded_2 ):
##    while eded_1 != eded_2:
##        if eded_1 > eded_2:
##            eded_1 = eded_1 - eded_2
##        else:
##            eded_2 = eded_2 - eded_1
##    return eded_1
##
##def EKOB( eded_1, eded_2 ):
##    eded1 = eded_1
##    eded2 = eded_2
##    while eded_1 != eded_2:
##        if eded_1 > eded_2:
##            eded_1 = eded_1 - eded_2
##        else:
##            eded_2 = eded_2 - eded_1
##    return eded1 * eded2 // eded_1
##    
##
##
##eded_1 = int(input('Eded daxil edin: '))
##eded_2 = int(input('Eded daxil edin: '))
##print(f'EBOB ( {eded_1} , {eded_2} ) -> {EBOB ( eded_1 , eded_2 )}')
##print(f'EKOB ( {eded_1} , {eded_2} )) -> {EKOB ( eded_1 , eded_2 )}')





'''Task 14'''


##def art(eded_1, eded_2, eded_3):
##
##    if eded_1 > eded_2:
##        eded_1, eded_2 = eded_2, eded_1
##    if eded_1 > eded_3:
##        eded_1, eded_3 = eded_3, eded_1
##    if eded_2 > eded_3:
##        eded_2, eded_3 = eded_3, eded_2
##
##    return eded_1, eded_2, eded_3
##
##eded_1 = int(input('Eded daxil edin: '))
##eded_2 = int(input('Eded daxil edin: '))
##eded_3 = int(input('Eded daxil edin: '))
##print( art(eded_1, eded_2, eded_3) )




'''Task 15'''

##def EBOB( eded_1, eded_2 ):
##    while eded_1 != eded_2:
##        if eded_1 > eded_2:
##            eded_1 = eded_1 - eded_2
##        else:
##            eded_2 = eded_2 - eded_1
##    return eded_1
##
##
##eded_1 = int(input('Sureti daxil edin: '))
##eded_2 = int(input('Mexreci daxil edin: '))
##
##eded1 = eded_1 // EBOB( eded_1, eded_2 )
##eded2 = eded_2 // EBOB( eded_1, eded_2 )
##    
##    
##    
##print ( f' {eded_1}/{eded_2} --> {eded1}/{eded2} ')



'''Task 16'''


def fun(eded):
    ters = 0
    while eded:
        reqem = eded % 10
        ters = reqem + (ters * 10)
        eded = eded // 10
    return ters
        

eded = int(input('Eded daxil edin: '))
print( fun (eded) )






























    
    
    






































            































        

    
