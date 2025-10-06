"""
void maxprofit(int arr[], int n)
{
    profit=0
    for(int i=1;i<n;i++)
    {
        if(arr[i]>arr[i-1])
            profit=profit+(arr[i]-arr[i-1])
    }
}
"""
arr=[1,5,3,8,12]

profit = 0
for i in range(1,len(arr)):
    if arr[i]>arr[i-1]:
        profit+=(arr[i]-arr[i-1])
print(profit)