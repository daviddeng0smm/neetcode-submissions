/*
1. Given a array of integers and target
2. I need to use 2 intergers to add up to target, and return the indicies of those two integers within the array
How I plan to solve
1. need to figure out if the exiting number's partner exist. To do that I will do target-current number to find its partner.
2. Figure out if that number exist.

*/


public class Solution {
    public int[] TwoSum(int[] nums, int target) {


        Dictionary<int, int> SeenMap = new Dictionary<int, int>(); // <number, indicie>
        for(int i = 0 ; i < nums.Length; i++){
            int NumToFind = target - nums[i];
            if(SeenMap.ContainsKey(NumToFind)){
                return new int[] { SeenMap[NumToFind], i };
            }
            else{
                SeenMap[nums[i]] = i;
            }
        }
        return new int[0];
    }
}
