class Solution {
    public boolean isAnagram(String s, String t) {
        HashMap<Character, Integer> map = new HashMap<>();
        int n=s.length();
        int m = t.length();
        if (s.length() != t.length()) {
            return false;
        }
        for(int i=0;i<n;i++){
            char c = s.charAt(i);
            if (!map.containsKey(c)) {
                map.put(c, 1);
            } else {
                map.put(c, map.get(c) + 1);
            }


            }
        for(int j=0;j<m;j++){
            char c = t.charAt(j);
            if (!map.containsKey(c)) {
                return false;
            } else {
                map.put(c, map.get(c) - 1);
            }
        }
        for (int count : map.values()) {
            if (count != 0) {
                return false;
            }
        }
    return true ;
    }
}
