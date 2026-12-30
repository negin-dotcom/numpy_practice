import numpy as np


# A grayscale image represented by a Numpy matrix. 
# Each pixel has an intensity between 0 and 255.
image = np.array([
    [10,  45, 120, 180, 240],
    [30,  80, 150, 200, 255],
    [60, 110, 170, 220, 245],
    [15,  90, 130, 190, 230],
    [40, 100, 160, 210, 250]
])


# ------------------
# 1. Select pixels with intensity greater than 100.
# ------------------
mask1 = np.zeros(image.shape, dtype=bool)
mask1 = image > 100


# ------------------
# 2. Exclude pixels greater than 220.
# ------------------
mask2 = np.zeros(image.shape, dtype=bool)
mask2 = image <= 220


# ------------------
# 3. Select only pixels that are divisible by 2.
# ------------------
mask3 = np.zeros(image.shape, dtype=bool)
mask3 = image % 2 == 0


# ------------------
# 4. Combine these conditions into one Boolean mask.
# ------------------
mask4 = mask1 & mask2 & mask3

# ------------------
# 5. Replace all pixels outside the mask with zero.
# ------------------
result = image.copy()
result[~mask4] = False 

# ------------------
# 6. Count how many pixels satisfy all conditions.
# ------------------
count = np.count_nonzero(mask4)

print("\n", "=" * 10, "Final Results", "=" * 10)
print("\nMask:\n", mask4)
print("\nResult:\n", result)
print("\nCount:", count, "\n")