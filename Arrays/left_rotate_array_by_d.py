"""
call left rotate by 1 - d times

OR
int temp[d]
for(int i=0;i<d;i++)
    temp[i]=arr[i]
for(int i=d;i<n;i++)
    arr[i-d]=arr[i]
for(int i=0;i<d;i++)
    int[n-d+i]=temp[i]

OR (best solution)
void leftRotate(int arr[], int n, int d)
{
    reverse(arr,0,d-1)
    reverse(arr,d,n-1)
    reverse(arr,0,n-1)
}
void reverse(int arr[], int low, int high)
{
    while(low<high)
    {
        swap(arr[low],arr[high])
        low++
        high--
    }
}
"""
arr =[1,2,3,4,5,6]
d=2

def reverse(arr,low,high):
    while low<high:
        temp = arr[low]
        arr[low]=arr[high]
        arr[high]=temp
        low+=1
        high-=1
    
def leftRotate(arr,d):
    n = len(arr)
    reverse(arr,0,d-1)
    reverse(arr,d,n-1)
    reverse(arr,0,n-1)

leftRotate(arr,d)
print(arr)