"""
int getWater(int arr, int n)
{
    int res=0
    int lmax[n], rmax[n]
    lmax[0]=arr[0]
    for(int i=1;i<n;i++)
        lmax[i] = max(arr[i],lmax[i-1])
    
    rmax[n-1]=arr[n-1]
    for(int i=n-2; i>=0; i--)
        rmax[i] = max(arr[i], rmax[i+1])

    for (int i=1; i<n; i++)
        res=res+(min(lmax[i],rmax[i])-arr[i])
}
"""
#O(n)
arr = [3,0,1,2,5]
n = len(arr)
res = 0

lmax = [0] * n
rmax = [0] * n

# Build lmax
lmax[0] = arr[0]
for i in range(1, n):
    lmax[i] = max(lmax[i-1], arr[i])

# Build rmax
rmax[n-1] = arr[n-1]
for i in range(n-2, -1, -1):
    rmax[i] = max(rmax[i+1], arr[i])

# Calculate trapped water
for i in range(n):
    res += min(lmax[i], rmax[i]) - arr[i]

print(res)  # Output: 6


#O(1)
arr = [3,0,1,2,5]
n = len(arr)
res = 0

left, right = 0, n - 1
left_max, right_max = 0, 0

while left <= right:
    if arr[left] <= arr[right]:
        if arr[left] >= left_max:
            left_max = arr[left]
        else:
            res += left_max - arr[left]
        left += 1
    else:
        if arr[right] >= right_max:
            right_max = arr[right]
        else:
            res += right_max - arr[right]
        right -= 1

print(res) 