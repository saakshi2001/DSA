"""
watch video: https://www.geeksforgeeks.org/batch/dsa-4/track/DSASP-Arrays/video/MTE2NQ%3D%3D

int res=arr[1]-arr[0]
int minval=arr[0]
for(int j=1;j<n;j++)
{
    res = max(res, arr[j]-minval)
    minval=min(minval,arr[j])
}
"""
arr=[2,3,10,6,4,8,1]

res=arr[1]-arr[0]
minval=arr[0]

for j in range(1,len(arr)):
    res= max(res,arr[j]-minval)
    minval=min(minval,arr[j])

print(res)