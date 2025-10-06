"""
void leaders(int arr[], int n)
{
    int curr_leader=arr[n-1]
    for(int i=n-2;i>=0;i--)
    {
        if(curr_leader<arr[i])
        {
            curr_leader = arr[i]
            print(curr_leader)
        }
    }
}
"""
arr=[7,10,4,10,6,5,2]

curr_leader=arr[len(arr)-1]
print(curr_leader, end=" ")
for i in range(len(arr)-2,0,-1):
    if curr_leader<arr[i]:
        curr_leader=arr[i]
        print(curr_leader, end=" ")