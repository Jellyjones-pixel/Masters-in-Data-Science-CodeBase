def lcs(s1, s2):
    """
    Calculate the length of the Longest Common Subsequence (LCS)
    between two strings s1 and s2 using dynamic programming.
    """
    m = len(s1)
    n = len(s2)
    
    # Create a 2D DP table with dimensions (m+1) x (n+1), initialized to 0
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    
    # Fill the DP table
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if s1[i - 1] == s2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1] + 1
            else:
                dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
    
    # The length of the LCS is stored in dp[m][n]
    return dp[m][n]

# Example usage:
s1 = "AGGTAB"
s2 = "GXTXAYB"
print("Length of LCS:", lcs(s1, s2))
