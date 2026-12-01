"""同一个小型整数规划，用五个求解器分别求解。

max 3*x + 2*y
s.t. x+y <= 4, x <= 2, x,y 为非负整数。
手算最优解：x=2, y=2, objective=10。
"""

import argparse
import json
import time


def solve_gurobi(log=True):
    import gurobipy as gp
    from gurobipy import GRB

    with gp.Model("first_model") as model:
        model.Params.OutputFlag = int(log)
        x = model.addVar(lb=0, ub=4, vtype=GRB.INTEGER, name="x")
        y = model.addVar(lb=0, ub=4, vtype=GRB.INTEGER, name="y")
        model.addConstr(x + y <= 4, name="capacity")
        model.addConstr(x <= 2, name="x_limit")
        model.setObjective(3 * x + 2 * y, GRB.MAXIMIZE)
        model.optimize()
        if model.Status != GRB.OPTIMAL:
            raise RuntimeError(f"Gurobi status={model.Status}")
        return {"status": "OPTIMAL", "x": x.X, "y": y.X, "objective": model.ObjVal}


def solve_copt(log=True):
    import coptpy as cp
    from coptpy import COPT

    env = cp.Envr()
    try:
        model = env.createModel("first_model")
        model.setParam(COPT.Param.Logging, int(log))
        x = model.addVar(lb=0, ub=4, vtype=COPT.INTEGER, name="x")
        y = model.addVar(lb=0, ub=4, vtype=COPT.INTEGER, name="y")
        model.addConstr(x + y <= 4, name="capacity")
        model.addConstr(x <= 2, name="x_limit")
        model.setObjective(3 * x + 2 * y, COPT.MAXIMIZE)
        model.solve()
        if model.status != COPT.OPTIMAL:
            raise RuntimeError(f"COPT status={model.status}")
        return {"status": "OPTIMAL", "x": x.x, "y": y.x, "objective": model.objval}
    finally:
        env.dispose()


def solve_cpsat(log=True):
    from ortools.sat.python import cp_model

    model = cp_model.CpModel()
    x = model.new_int_var(0, 4, "x")
    y = model.new_int_var(0, 4, "y")
    model.add(x + y <= 4)
    model.add(x <= 2)
    model.maximize(3 * x + 2 * y)
    solver = cp_model.CpSolver()
    solver.parameters.log_search_progress = log
    solver.parameters.num_search_workers = 1
    status = solver.solve(model)
    if status != cp_model.OPTIMAL:
        raise RuntimeError(f"CP-SAT status={solver.status_name(status)}")
    return {"status": "OPTIMAL", "x": solver.value(x), "y": solver.value(y),
            "objective": solver.objective_value}


def solve_scip(log=True):
    from pyscipopt import Model

    model = Model("first_model")
    if not log:
        model.hideOutput()
    try:
        x = model.addVar(name="x", vtype="I", lb=0, ub=4)
        y = model.addVar(name="y", vtype="I", lb=0, ub=4)
        model.addCons(x + y <= 4, name="capacity")
        model.addCons(x <= 2, name="x_limit")
        model.setObjective(3 * x + 2 * y, "maximize")
        model.optimize()
        if model.getStatus() != "optimal":
            raise RuntimeError(f"SCIP status={model.getStatus()}")
        return {"status": "OPTIMAL", "x": model.getVal(x), "y": model.getVal(y),
                "objective": model.getObjVal()}
    finally:
        model.freeProb()


def solve_highs(log=True):
    import highspy as hs

    model = hs.Highs()
    model.setOptionValue("output_flag", log)
    x = model.addVariable(lb=0, ub=4, type=hs.HighsVarType.kInteger, name="x")
    y = model.addVariable(lb=0, ub=4, type=hs.HighsVarType.kInteger, name="y")
    model.addConstr(x + y <= 4, name="capacity")
    model.addConstr(x <= 2, name="x_limit")
    model.maximize(3 * x + 2 * y)
    if model.getModelStatus() != hs.HighsModelStatus.kOptimal:
        raise RuntimeError(f"HiGHS status={model.modelStatusToString(model.getModelStatus())}")
    return {"status": "OPTIMAL", "x": model.val(x), "y": model.val(y),
            "objective": model.getObjectiveValue()}


SOLVERS = {"gurobi": solve_gurobi, "copt": solve_copt, "cpsat": solve_cpsat,
           "scip": solve_scip, "highs": solve_highs}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--solver", choices=["all", *SOLVERS], default="all")
    parser.add_argument("--quiet", action="store_true", help="关闭详细求解日志")
    args = parser.parse_args()
    selected = SOLVERS if args.solver == "all" else {args.solver: SOLVERS[args.solver]}
    failures = 0
    for name, solve in selected.items():
        start = time.perf_counter()
        try:
            result = solve(log=not args.quiet)
            if any(abs(result[key] - expected) > 1e-6
                   for key, expected in {"x": 2, "y": 2, "objective": 10}.items()):
                raise RuntimeError(f"求解结果和手算最优解不符：{result}")
            result["elapsed_seconds"] = round(time.perf_counter() - start, 6)
            print(name, json.dumps(result, ensure_ascii=False))
        except Exception as exc:
            failures += 1
            print(name, "FAILED:", str(exc))
    raise SystemExit(1 if failures else 0)


if __name__ == "__main__":
    main()
