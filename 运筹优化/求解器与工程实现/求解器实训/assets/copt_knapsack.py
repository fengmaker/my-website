"""0-1 背包和 LP 松弛；运行时加 --relax 可以观察分数解。"""

import argparse

import coptpy as cp
from coptpy import COPT


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--relax", action="store_true")
    args = parser.parse_args()
    weights = [2, 3, 4, 5]
    values = [3, 4, 5, 8]
    capacity = 8

    env = cp.Envr()
    try:
        model = env.createModel("knapsack_lp" if args.relax else "knapsack_mip")
        variables = model.addVars(
            len(weights), lb=0, ub=1,
            vtype=COPT.CONTINUOUS if args.relax else COPT.BINARY, nameprefix="take")
        model.addConstr(cp.quicksum(weights[i] * variables[i] for i in range(len(weights)))
                        <= capacity, name="capacity")
        model.setObjective(cp.quicksum(values[i] * variables[i] for i in range(len(values))),
                           COPT.MAXIMIZE)
        model.solve()
        if model.status != COPT.OPTIMAL:
            raise RuntimeError(f"没有得到最优解，status={model.status}")
        print("Mode:", "LP relaxation" if args.relax else "0-1 knapsack")
        print("Objective:", model.objval)
        for i in range(len(weights)):
            print(f"item {i + 1}: weight={weights[i]}, value={values[i]}, take={variables[i].x:g}")
    finally:
        env.dispose()


if __name__ == "__main__":
    main()
