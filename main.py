import AeroSolver as AS
import Optimization as op 
from scipy.optimize import Bounds
import animation
import argparse

parser = argparse.ArgumentParser()
parser.add_argument('-opt', help='Select which optimizer to use from list of: slsqp, penalty_grad, penalty_dfo.',
                    type=str, default='slsqp')
args = parser.parse_args()

mycl = 0.6      # Lift coefficient constraint, i.e. target lift coefficient
mycm = -0.05    # Moment coefficient constraint, i.e. target moment coeff.
alpha = 3.      # Angle of attack
mach = 0.3488   # Mach number
Re = 8072621.7  # Reynolds number
T = 238.62      # 1976 US Standard Atmosphere temperature @ sea level (K)

solver = AS.AeroSolver("naca0012.dat",Re,alpha,mycl)

op_problem = op.Optimization(solver)

# Add cl constraint
cl_const = lambda cst: op_problem.cl(cst) - mycl #0 = clfunc - mycl. This is eq
cm_const = lambda cst: op_problem.cm(cst) - mycm # Moment constraint, defined as eq
op_problem.add_con(cl_const,lambda cst: op_problem.cl_grad(cst),"eq")
op_problem.add_con(cm_const, lambda cst: op_problem.cm_grad(cst), "ineq")
# Problem bounds for slsqp
bounds = Bounds([-.1,-.1,-.1,-.1,-.5,-.5,-.5,-.5],[.5,.5,.5,.5,.1,.1,.1,.1])
if args.opt == 'slsqp':
    op_problem.slsqp(bounds=bounds)
elif args.opt == 'penalty_grad':
    op_problem.penalty()
elif args.opt == 'penalty_dfo':
    op_problem.penalty(dfo=True, max_iter=20, tau_min=1e-3)
else:
    print('\n#############################################\n')
    print('Optimization option not found, quitting.')
    print('\n#############################################')
    
    exit(1)