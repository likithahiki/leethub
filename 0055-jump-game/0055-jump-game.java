class Solution {
    public boolean canJump(int[] nums) {
        int maxReach = 0;

        for (int i = 0; i < nums.length; i++) {
            // If the current index is beyond our farthest reachable index, we are stuck
            if (i > maxReach) {
                return false;
            }
            // Update the farthest index reachable from the current position
            maxReach = Math.max(maxReach, i + nums[i]);
            
            // Early exit if we can already reach or pass the last index
            if (maxReach >= nums.length - 1) {
                return true;
            }
        }

        return true;
    }
}
