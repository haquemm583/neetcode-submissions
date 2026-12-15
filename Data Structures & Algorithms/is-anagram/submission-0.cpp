class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.length() != t.length())
        {
            return false;
        }

        unordered_map<char, int> S;
        unordered_map<char, int> T;
        
        for(int i = 0; i < s.size(); i++)
        {
            S[s[i]]++;
            T[t[i]]++;
        }

        for(auto pair : S)
        {
            if(S[pair.first] != T[pair.first])
            {
                return false;
            }
        }
        return true;
    }
};
