"""
void moveZeros(int arr[], int n)
{
    count=0
    for(int i=0;i<n;i++)
    {
        if(arr[i]!=0)
        {
            swap(arr[i],arr[count])
            count++
        }
    }
}
"""
arr = [12, 5, 0 , 0, 8, 0, 9]
count = 0
for i in range(len(arr)):
    if arr[i]!=0:
        temp = arr[count]
        arr[count]=arr[i]
        arr[i]=temp

        count+=1
        
print(arr)