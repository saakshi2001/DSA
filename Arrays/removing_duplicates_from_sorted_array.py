"""
int remDup(int arr[], int n)
{
    res=1
    for(int i=0;i<n;i++)
    {
        if(arr[i]!=arr[res-1])
        {
            arr[res]=arr[i]
            res++
        }
    }
}
"""
arr =[10,20,20,30,30,30]

res=1
for i in range(len(arr)):
    if arr[i] != arr[res-1]:
        arr[res]=arr[i]
        res+=1

print(res)
