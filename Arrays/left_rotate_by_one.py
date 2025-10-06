"""
int leftRotByOne(int arr[], int n)
{
    int firstele = arr[0]
    for(i=1;i<n;i++)
    {
        arr[i-1]=arr[i]
    }
    arr[n-1]=firstele
}
"""
arr=[1,2,3,4,5,6]
temp =arr[0]
for i in range(1,len(arr)):
    arr[i-1] = arr[i]
arr[len(arr)-1] = temp

print(arr)
