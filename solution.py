def cheat_sort(seq):
    seq.sort()

def merge_sort_new_list(seq):
    if len(seq) == 0: 
        return seq
    if len(seq) == 1:
        return seq
    else:
        idx_split = len(seq) // 2
        left = seq[:idx_split]
        right = seq[idx_split:]
        
        left_sorted = merge_sort_new_list(left)
        right_sorted = merge_sort_new_list(right)
        
        return merge(left_sorted, right_sorted)

def merge_sort(seq):
    if len(seq) <= 1:
        return seq
    
    mid = len(seq) // 2

    left = seq[:mid]
    merge_sort(left)

    right = seq[mid:]
    merge_sort(right)

    m = merge(left, right)

    for i in range(len(seq)):
        seq[i] = m[i]
    



def cheat_merge(left, right):
    return sorted(left + right)

def merge(left, right): 
    out = []
    idx_left = 0
    idx_right = 0
    while (idx_left < len(left)) and (idx_right < len(right)): 
        if left[idx_left] < right[idx_right]:
            out.append(left[idx_left])
            idx_left += 1
        else:
            out.append(right[idx_right])
            idx_right += 1
    out.extend(left[idx_left:])
    out.extend(right[idx_right:])
    return out

# def merge_2(left, right):
#     out = []
#     idx_left = idx_right = 0
#     while (idx_left < len(left)):
#         if left[idx_left] < right[idx_right]:
#             out.append(left[idx_left])
#             idx_left += 1

#     while (idx_right < len(right)):
#         if right[idx_right] < left[idx_right]:
#             out.append(right[idx_right])
#             idx_right += 1
# if __name__ == "__main__":
#     left = [1,3,5,7,9]
#     right = [50,51,52,53,54]
#     print(merge(left, right))
#     print(merge_2(left, right))