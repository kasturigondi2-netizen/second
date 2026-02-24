def analyze_activity(activity,threshold):
    freq={}
    for user in activities:
        freq[user]=freq.get(user,0)+1
    active_users={}
    for user in freq:
        if freq[user]>=threshold:
            active_users[user]=freq[user]
    most_active=" "
    max_count=0
    for user in active_users:
        if active_users[user]>max_count:
            max_count=active_users[user]
            most_active=user
    return
