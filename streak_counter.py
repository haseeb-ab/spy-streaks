def count_streaks(days):
    finished=[]
    count=0
    previous= days[0]
    for day in days:
        if day==previous:
            count+=1
        else:
            finished.append((previous,count))
            previous=day
            count=1
    finished.append((previous,count))
    return finished

def count_long_streaks(streaks, min_length):
    long_days=[streak[1]>=min_length for streak in streaks]
    return sum(long_days)



if __name__ == "__main__":
    print(count_long_streaks(count_streaks([1,0,1,1,1,1,1,0,0,0,0,0,0,0,1,0,1,1,0,0]),5))
