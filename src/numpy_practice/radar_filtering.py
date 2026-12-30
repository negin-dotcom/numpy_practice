import numpy as np 


# Radar data filtering.
detections = np.array([
    [100,  -40,  20],
    [250,  -60,  10],
    [500,  -30, -15],
    [150,  -20,   5],
    [800,  -70,  30],
    [300,  -45, -10],
    [600,  -35,   0],
    [200,  -55,  25]
])


# ------------------
# 1. Distance must be between 100 and 600 meters (inclusive).
# ------------------
mask1 = np.logical_and(detections[:, 0] >= 100, detections[:, 0] <= 600)

# ------------------
# 2. Signal strength must be greater than -50 dB.
# ------------------
mask2 = detections[:, 1] > -50

# ------------------
# 3. Velocity must not be zero.
# ------------------
mask3 = detections[:, 2] != 0

mask4 = mask1 & mask2 & mask3

result = detections.copy()
result[~mask4] = 0 

count = np.count_nonzero(mask4)

print("\n", "=" * 10, "Final Results", "=" * 10)
print("\nMask:\n", mask4[:, np.newaxis])
print("\nResult:\n", result)
print("\nCount:", count, "\n")