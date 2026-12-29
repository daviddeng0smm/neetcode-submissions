public class Solution
{
    public bool hasDuplicate(int[] nums)
    {
        HashSet<int> answerSet = new HashSet<int>();
        for (int i = 0; i < nums.Length; i++)
        {
            if (answerSet.Contains(nums[i])){
                return true;
            }
            else {
                answerSet.Add(nums[i]);
            }
        }
        return false;
    }
}