
def twin_agent(tasks,state):
    result=[]
    for _,t in tasks.iterrows():
        best=None
        score=999
        for _,n in state.iterrows():
            s=.4*n.cpu+.3*n.latency+.3*n.memory
            s-=t.criticality*.2
            if s<score:
                score=s
                best=n.id
        result.append(best)
    return result
