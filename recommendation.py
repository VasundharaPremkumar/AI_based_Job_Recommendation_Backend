import heapq
from heuristics import heuristic_score

def best_first_search(jobs, user):
    heap = []

    # enumerate gives us 'i', a unique index for every job
    for i, job in enumerate(jobs):
        score = heuristic_score(job, user)
        # We add 'i' as a tie-breaker. 
        # Python compares: -score -> i. 
        # Since 'i' is always unique, it never tries to compare 'job' dicts.
        heapq.heappush(heap, (-score, i, job)) 

    result = []
    # Extract top 5
    while heap and len(result) < 5:
        # The pop returns (-score, i, job), we only want the job [2]
        result.append(heapq.heappop(heap)[2])

    return result