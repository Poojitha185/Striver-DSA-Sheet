#Time Complexity: O(N log N + N * M). Sorting the entire job array natively takes O(N log N) time. The outer loop traverses the N jobs, and the inner loop travels backward up to the maximum deadline M, resulting in an additional worst-case time complexity of O(N * M).
#Space Complexity: O(M). We strictly allocate auxiliary memory for the timeline tracking array which scales linearly with the absolute highest deadline integer M.

#A job with larger profit is more valuable because every scheduled job consumes exactly one time slot. Therefore, profitable jobs should be considered before less profitable jobs.
#After a job is chosen, placing it in the latest free slot before its deadline is safe. This keeps earlier slots open for jobs that may have smaller deadlines. If no valid slot exists for that job, scheduling it would block a better already chosen set, so it is skipped.
#This greedy choice works because each accepted job is placed without reducing the chance of scheduling other high-profit jobs as much as possible

class job:
    def __init__(self,job_id ,deadline, profit):
        self.job_id = job_id
        self.deadline = deadline
        self.profit = profit

def job_sequencing(jobs,n):  
  jobs.sort(key=lambda job:job.profit, reverse=True)
  totalprofit=0
  cnt=0
  maxdeadline=max(job.deadline for job in jobs)
  job_allocation=[-1]*(maxdeadline+1)
  for i in range(n):
     for j in range(jobs[i].deadline,0,-1):
        if(job_allocation[j]==-1):
           cnt+=1
           job_allocation[j]=jobs[i].job_id
           totalprofit+=jobs[i].profit
           break
  return cnt,totalprofit

import ast
arr = ast.literal_eval(input("enter jobs: "))          #ast.literal_eval(input())	Converts Python-like input into actual objects safely
jobs = []
for i in arr:
    jobs.append(job(i[0], i[1], i[2]))
n = len(jobs)

cnt, totalprofit = job_sequencing(jobs, n)
print(f"Number of jobs scheduled: {cnt}")
print(f"Total profit: {totalprofit}")


     