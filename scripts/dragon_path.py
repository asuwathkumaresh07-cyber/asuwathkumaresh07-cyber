"""Food-seeking dragon routing. Empty cells are transit, never food."""
from collections import deque
from datetime import timedelta
import math


def plan_dragon(counts,today):
    start=today-timedelta(days=364)
    grid_start=start-timedelta(days=(start.weekday()+1)%7)
    columns=((today-grid_start).days+7)//7
    foods={}
    for offset in range((today-grid_start).days+1):
        day=grid_start+timedelta(days=offset)
        count=counts.get(str(day),0) if day>=start else 0
        if count>0:
            foods[(offset//7,offset%7)]={'x':offset//7,'y':offset%7,'date':str(day),'count':count}
    remaining=set(foods)
    # Begin beside the earliest active column, so the first meal is immediate.
    first=min(foods) if foods else (0,3)
    spawn=(first[0]-1,first[1])
    body=deque([(spawn[0]-i,spawn[1]) for i in range(3)])
    frames=[{'head':list(body[0]),'length':3.,'eaten':0,'ate':None,'body':[list(p) for p in body]}]
    directions=[(1,0),(0,1),(-1,0),(0,-1)]
    eaten=0;last_direction=(1,0);idle=0

    def neighbors(p):
        ordered=[last_direction]+[d for d in directions if d!=last_direction]
        for dx,dy in ordered:
            q=(p[0]+dx,p[1]+dy)
            if -3<=q[0]<=columns and -1<=q[1]<=7:yield q

    def path_to(goals):
        blocked=set(list(body)[:-1])
        queue=deque([body[0]]);previous={body[0]:None}
        goal=None
        while queue:
            p=queue.popleft()
            if p in goals and p!=body[0]:goal=p;break
            for q in neighbors(p):
                if q not in blocked and q not in previous:
                    previous[q]=p;queue.append(q)
        if goal is None:return None
        route=[]
        while goal!=body[0]:route.append(goal);goal=previous[goal]
        return list(reversed(route))

    def safe_move(nxt):
        future=deque(body)
        next_eaten=eaten+(nxt in remaining)
        capacity=math.ceil(3+next_eaten*.22)
        if nxt in future and not (nxt==future[-1] and len(future)>=capacity):return False
        future.appendleft(nxt)
        while len(future)>capacity:future.pop()
        if len(remaining)==1 and nxt in remaining:return True
        blocked=set(list(future)[:-1]);tail=future[-1]
        queue=deque([nxt]);seen={nxt}
        while queue:
            p=queue.popleft()
            if p==tail:return True
            for q in neighbors(p):
                if q not in blocked and q not in seen:seen.add(q);queue.append(q)
        return False

    while remaining:
        path=path_to(remaining)
        if path and safe_move(path[0]):
            nxt=path[0]
        else:
            # Follow the vacating tail to reopen space, rather than sweep the grid.
            tail_path=path_to({body[-1]})
            if tail_path and safe_move(tail_path[0]):nxt=tail_path[0]
            else:
                choices=[q for q in neighbors(body[0]) if safe_move(q)]
                if not choices:raise ValueError('Dragon has no collision-free path to remaining food')
                nxt=choices[0]
        old_head=body[0]
        last_direction=(nxt[0]-old_head[0],nxt[1]-old_head[1])
        ate=None
        if nxt in remaining:
            remaining.remove(nxt);eaten+=1;ate=foods[nxt]['date'];idle=0
        else:idle+=1
        length=3+eaten*.22
        capacity=math.ceil(length)
        allowed_tail=nxt==body[-1] and len(body)>=capacity
        if nxt in body and not allowed_tail:raise ValueError('Dragon path collided with its body')
        body.appendleft(nxt)
        while len(body)>capacity:body.pop()
        frames.append({'head':list(nxt),'length':round(length,4),'eaten':eaten,'ate':ate,'body':[list(p) for p in body]})
        if len(frames)>10000 or idle>1200:raise ValueError('Dragon routing stalled')
    return {'columns':columns,'grid_start':str(grid_start),'from':str(start),'to':str(today),
            'foods':list(foods.values()),'frames':frames,'spawn':list(spawn),'growth_per_food':.22,
            'strategy':'nearest reachable active day using breadth-first search; avoid current body'}


def public_plan(plan):
    return {**plan,'frames':[{k:v for k,v in f.items() if k!='body'} for f in plan['frames']]}
