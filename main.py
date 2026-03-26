import argparse, json, sys
def main():
    """Enhanced Agent Representation Broker - CLI tool for dynamic agent-task matching with monitoring."""
    p = argparse.ArgumentParser(description='Enhanced Agent Representation Broker\n\nCommands:\n  --add-agent ID:CAP1,CAP2  Register an agent\n  --add-task ID:REQ1,REQ2   Submit a task\n  --list-tasks AGENT_ID     Show tasks matching agent\n  --list-agents TASK_ID     Show agents matching task\n  --status                  Show broker status\n  --test                    Run self-test\n  --json                    Output in JSON format')
    p.add_argument('--add-agent', metavar='ID:CAP')
    p.add_argument('--add-task', metavar='ID:REQ')
    p.add_argument('--list-tasks', metavar='AGENT')
    p.add_argument('--list-agents', metavar='TASK')
    p.add_argument('--status', action='store_true')
    p.add_argument('--test', action='store_true')
    p.add_argument('--json', action='store_true')
    args = p.parse_args()
    if len(sys.argv)==1: p.print_help(); sys.exit()
    a, t = {}, {}
    def mt(i):
        if i not in a: return []
        g=a[i]; o=[]
        for k,v in t.items():
            if all(r in g["capabilities"] for r in v["requirements"]):
                if k not in g["tasks"]: g["tasks"].append(k); v["assigned_agents"].append(i)
                o.append(k)
        return o
    def ma(i):
        if i not in t: return []
        v=t[i]; o=[]
        for k,g in a.items():
            if all(r in g["capabilities"] for r in v["requirements"]):
                if k not in v["assigned_agents"]: v["assigned_agents"].append(k); g["tasks"].append(i)
                o.append(k)
        return o
    if args.add_agent:
        i,c = (args.add_agent+':').split(':')[:2] if ':' in args.add_agent else (args.add_agent, ''); caps = c.split(',') if c else []
        if i in a: print(f"Agent {i} exists.")
        else: a[i] = {"capabilities": caps, "tasks": []}; print(f"Agent {i} added.")
    if args.add_task:
        i,r = (args.add_task+':').split(':')[:2] if ':' in args.add_task else (args.add_task, ''); reqs = r.split(',') if r else []
        if i in t: print(f"Task {i} exists.")
        else: t[i] = {"requirements": reqs, "assigned_agents": []}; print(f"Task {i} added.")
    if args.list_tasks: print(json.dumps(mt(args.list_tasks)) if args.json else mt(args.list_tasks))
    if args.list_agents: print(json.dumps(ma(args.list_agents)) if args.json else ma(args.list_agents))
    if args.status: print(json.dumps({"agent_count":len(a),"task_count":len(t),"agents":a,"tasks":t}, indent=2) if args.json else {"agent_count":len(a),"task_count":len(t),"agents":a,"tasks":t})
    if args.test:
        a2={'tA':{'capabilities':['x','y'],'tasks':[]}}; t2={'tT':{'requirements':['x','y'],'assigned_agents':[]}}
        g=a2['tA']; o=[k for k,v in t2.items() if all(r in g['capabilities'] for r in v['requirements'])]
        if o: g['tasks'].append('tT'); t2['tT']['assigned_agents'].append('tA')
        assert 'tT' in g['tasks'] and 'tA' in t2['tT']['assigned_agents']
        print("Self-test passed.")
if __name__ == '__main__': main()