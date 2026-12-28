def check_hori(data,locate,player):
    win=True
    count=0
    for i in range(locate[0],len(data)-1):
        if data[i][locate[0]]!=data[i+1][locate[0]]:
            return False
            break
        count=count+1
        if count==3:
            win=player
            return win
            break
def check_winner(data):
    winning=False
    locate=[0,0]
    for i in range(len(data)):
        for j in range(len(data[i])):
            if data[i][j]!=0 :
                locate=[i,j]
                winning=check_hori(data,locate,data[i][j])
    if winning != False:
        return winning
    else:
        return False

word=[[1,1,1,1],[1,1,1,1]]
win=check_winner(word)
print(win)
