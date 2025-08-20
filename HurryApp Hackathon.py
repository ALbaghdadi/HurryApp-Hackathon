frames = [1,2,3,5,6,10,11,16]
min_frames = 1
max_frames = 1

for i in frames :
    if min_frames > i :
        min_frames = i
    if max_frames <i :
        max_frames = i
    
missing = []
for j in range(min_frames,max_frames+1):
    if j not in frames :
        missing.append(j)

gaps= []
indicator = 0
missing.append(0)
longest_indicator = 0
for k in range (len(missing)-1) :
    if(indicator == 0):
        start = missing[k]
    
    if(missing[k+1]==missing[k]+1):
        indicator = indicator+1
    else :
        end = missing[k]
        interval = [start,end]
        if(indicator>longest_indicator):
            longest_gap = interval
            longest_indicator = indicator
        indicator = 0
        gaps.append(interval)
missing.pop()
output = { "gaps":gaps ,
          "longest_gap":longest_gap,
          "missing_count":len(missing)}


print(output)
 #input [1,2,3,5,6,10,11,16]


# { "gaps":[[4,4],[7,9],[12,15]],
#    "longest_gap":[12,15],
#    "missing_count":8
 

# }