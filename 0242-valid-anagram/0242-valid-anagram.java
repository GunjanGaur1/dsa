class Solution {
    public boolean isAnagram(String s, String t) {
        int n=s.length();
        int m=t.length();
        if (n != m) return false;
        HashMap<Character, Integer> map = new HashMap<>();

        for(int i=0;i<n;i++){
            char c =  s.charAt(i);
            if(!map.containsKey(c)){
                map.put(c,1);
            }
            else{
                map.put(c,map.get(c)+1);
            }

        }

        for(int j=0;j<m;j++){
            char c =  t.charAt(j);
            if(map.containsKey(c)){
                map.put(c,map.get(c)-1);
            }
            else{
                return false;
            }

        }
        for (int value : map.values()) {
            if (value != 0) {
                return false;
            }
        }

        return true;

    }
}