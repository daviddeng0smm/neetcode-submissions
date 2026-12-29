public class Solution {
    public bool IsAnagram(string s, string t) {
        if (s.Length != t.Length)
        {
            return false;
        }

        Dictionary<char, int> HashMapForT = new Dictionary<char, int>();
        Dictionary<char, int> HashMapForS = new Dictionary<char, int>();

        for (int i = 0; i < s.Length; i++) {
            // Count characters in s
            if (HashMapForS.ContainsKey(s[i]))
            {
                HashMapForS[s[i]] += 1;
            }
            else {
                HashMapForS[s[i]] = 1;
            }

            // Count characters in t
            if (HashMapForT.ContainsKey(t[i]))
            {
                HashMapForT[t[i]] += 1;
            }
            else {
                HashMapForT[t[i]] = 1;
            }
        }

        // Compare character counts
        foreach (var kvp in HashMapForT)
        {
            if (!HashMapForS.ContainsKey(kvp.Key) || HashMapForS[kvp.Key] != kvp.Value)
            {
                return false;
            }
        }

        return true;
    }
}
