public class Solution
{
    public bool hasDuplicate(int[] nums)
    {
        List<int> answerSet = new List<int>();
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