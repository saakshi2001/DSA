"""
void printfreq(int arr[], int n)
{
    int freq=1
    i=1
    while(i<n)
    {
        while(i<n && arr[i]==arr[i-1])
        {
            freq++;
            i++
        }
        print(arr[i-1] " + " freq)
        i++
        freq=1
    }
    if(n==1 || arr[n-1]!=arr[n-2])
        print(arr[n-1] " + " 1)
}
"""
arr =[10,10,12,12,12,40,40,50]


freq=1
i=1
while(i<len(arr)):
    while(i<len(arr) and arr[i]==arr[i-1]):
        freq+=1
        i+=1
    print(f"{arr[i-1]} - {freq}")
    i+=1
    freq=1

if(len(arr)==1 or arr[len(arr)-1]!=arr[len(arr)-2]):
    print(f"{arr[len(arr)-1]} - 1")