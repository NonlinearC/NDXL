# Simulation
We have used the <b>[simulate()](api/network.md/#ndxl.network.network.simulate)</b> method several times now to perform the numerical integration and give us some form of output.

- But, what actually goes on behind the scenes in this method?
- How do we choose a different simulation method?
- How many choices of simulation method are there?
- What parameters does each method take?
- Are vertices evaluated before edges, edges before vertices, or all at the same time?
- What if a simulation fails?

All this and more will be covered in this section.

## Understanding the Method
Firstly, what does <b>[simulate()](api/network.md/#ndxl.network.network.simulate)</b> actually do?

The short answer is, <b>it simulates the network that called the method</b>.

The more complete answer is, given an integration method, and the parameters associated with that method, the state vectors of the vertices and edges within the network evolve numerically according to their dynamics and/or noise functions.
Any vertex or edge that does not have a dynamics function is said to be <b>static</b>, and those without noise are said to be <b>quiet</b>; the state vector of a <b>static, quiet</b> agent <u>does not evolve over time</u>.

Integration methods are categorised into the following groups:

- Static/adaptive stepping
- Explicit/implicit stage evaluations
- Deterministic/stochastic methods

### Static vs. Adaptive stepping
Numerical integration approximates the solution to the IVP $\frac{dx}{dt}=f(x,~t);~y(t=t0)=y_0$ from $t_0$ to $t_f$.
The first step is subdividing the interval $[t_0,~t_f]$ into blocks of width $h$, which is called the step size ("how far forward in time does the method step?").
Next, each interval is further subdivided into $i$ intervals of width $c_ih$, where $c_i<1$ and is not necessarily constant.
The integrand $f$ is then evaluated at the right-hand side of each sub-subinterval, and the solution at $t+h$ is approximated by computing a weighted sum of the areas defined by the intervals between $t$ and $t+h$.

Methods where $h$ is constant are called static methods, because $h$ is static (provided by the user), and the interval width - and hence number of intervals - is fixed.
Adaptive methods automatically adjust $h$ based on an estimated error in the solution, scaled by a user-defined absolute $atol$ and relative $rtol$ tolerance; larger errors result in smaller step-sizes, and vice versa.
Adaptive methods may also retry a step if the error is deemed too large, in an attempt to maintain the desired level of accuracy - overall, however, they take far fewer steps than static methods, while often being more accurate because of the explicit error calculations.

### Explicit vs. Implicit Stages
The sub-subintervals described in the previous section all result in what are called intermediate stages.
An intermediate stage is the solution vector at one of the sub-subintervals, which is then used to calculate the next intermediate stage.
Some methods calculate the first stage, then use it to calculate the second, and so on; these are called explicit methods, because each stage is explicitly and independently evaluated, and fed into the calculation for the next stage.
Other methods calculate all stages simultaneously; these are called implicit methods, and, while more expensive computationally than explicit methods, offer far superior performance for highly stiff dynamics.

### Deterministic vs. Stochastic Methods
If an agent has only a dynamics but not a noise function, it is said to have purely deterministic dynamics, because the result responds deterministically to different initial conditions.
If a noise function is present, the dynamics become stochastic, because the result now depends on a random walk goverened by Brownian motion i.e., identical initial conditions can result in different but statistically correlated outcomes.

As such, deterministic methods solve deterministic dynamics, whereas stochastic methods are used for stochastic dynamics.
Stochastic methods factor in noise by assuming the functions return a diffusion matrix, whose entry $ij$ represents the noise amplitude of component $i$ of the agent's state vector due to <b>[noise channel](api/channel.md)</b> $j$.
The diffusion matrix is then multiplied with a vector of Wiener increments representing the Brownian path for that agent.

Adaptive stochastic methods take this process a step further; when a step is rejected, one cannot ignore the generated Wiener increment for that step, as doing so destroys statistical information associated with that particular path.
This is where Rejection Sampling with Memory (RSwM) comes in; the rejected increment is preserved, and a new, in-between increment is generated corresponding to a smaller $h$ than the one associated with the rejected step.
Once this step is complete, the solver advances to the step associated with the previous Wiener increment, and this whole process preserves the statistical and distribution properties associated with the Wiener path in question.

## Choosing a Simulation Method
First, the method of choice must match the dynamics present in the network, as well as whatever constraints one might have for that particular network.

- Use static methods if you need a consistent time-scale and do not care about local error. This is ideal for simulating time-sensitive events such as cascading failures (provided $h$ is sufficiently small)
- Use adaptive methods for most networks. If events occur at known times, use the time-stops functionality of the <b>[simulate()](api/network.md/#ndxl.network.network.simulate)</b> method to force the solver to evaluate those times.
- Use explicit methods when dynamics are non-stiff to moderately stiff. Methods like Dormand-Prince can also handle somewhat stiff networks reasonably well.
- Use implicit methods when dynamics are highly to extremely stiff, and/or large initial transient behaviour needs to be damped out quickly.
- Use deterministic methods when no stochastic agents are present.
- Use stochastic methods when at least one stochastic agent is present.

The method of choice is simply passed into the <b>[simulate()](api/network.md/#ndxl.network.network.simulate)</b> function after the simulation duration.
You can pass either a string or the `NDXL` methods helper; some methods have multiple aliases (listed below):

```python
# Use default Dormand-Prince explicit adaptive method
nwk.simulate(10.)

# Use static Ralston with step size of 0.05 (default 0.1)
nwk.simulate(10., method="ralston", h=0.1)

# Use adaptive Cash-Karp with atol 1e-6 (default 1e-7) and rtol 1e-3 (default 1e-6)
nwk.simulate(10., method=ndxl.methods.rkck, atol=1e-6, rtol=1e-3)

# Use implicit Radau IIA method with default atol and rtol
nwk.simulate(10., method="radau")

# Use stochastic Heun-Euler method with atol 1e-6 (default 1e-3)
nwk.simulate(10., method=ndxl.methods.heun, atol=1e-6)
```

## Simulation Methods
The table below details the method name, the `NDXL` helper method and aliases, and the `Python string` and aliases used to specify the various integration methods implemented in `NDXL`.
Details on the methods' classifications can be found in the <b>[simulation documentation](api/network.md/#ndxl.network.network.simulate)</b> in the <b>[API reference](api/index.md)</b>,

| Method | Helper | Helper Alias | String | String Aliases |
| :---: | :---: | :---: | :---: | :---: |
| Ralston | ndxl.methods.ralston |  | "ralston" |  |
| Nystr&ouml;m | ndxl.methods.nystrom |  | "nystrom" |  |
| Dormand-Prince | ndxl.methods.dopri | ndxl.methods.dormandprince | "dopri" | "dormand-prince" |
| Cash-Karp | ndxl.methods.rkck | ndxl.methods.cashkarp | "rkck" | "cash-karp" |
| Euler-Maruyama | ndxl.methods.euler | ndxl.methods.maruyama | "euler" | "euler-maruyama" |
| Heun-Euler | ndxl.methods.heun |  | "heun" | "heun-euler" |
| Radau IIA | ndxl.methods.radau |  | "radau" | "radau iia"</br>"radau 2a" |

!!! note
	For specifying methods by their string name, the strings are not case-sensitive, and surrounding whitespace is trimmed before evaluation.
	Additionally, any hyphen may be omitted or replaced by a space.

## Forcing Evaluations {#timestops}


## Call Order
The call order describes the sequence of events involved in simulating a network, going from callbacks to dynamics/noise evaluations, to intermediate stage evaluations, to everything in between.
We describe here the general steps taken by the integration methods, though it should be noted that explicit and implicit methods implement each step slightly differently.

1. If <b>[network time](api/network.md/#ndxl.network.network.time)</b> is zero, evaluate the network callback (if provided)
    1. If network callback raises external error, raise <b>[NDXL_SIM_ERR](api/core.md/#ndxl.core.NDXL_SIM_ERR)</b> internally and return <b>[NDXL_ERR](api/core.md/#ndxl.core.NDXL_ERR)</b>
1. Set `T` to <b>[network time](api/network.md/#ndxl.network.network.time)</b>, and `Endtime` to <b>[network time](api/network.md/#ndxl.network.network.time)</b> plus the <b>[simulation duration](api/network.md/#ndxl.network.network.simulate)</b>
    * Static methods: set `Steps` equal to simulation duration divided by step size
1. Set `h` to initial step size
    1. Adaptive methods: automatically determine step size based on Hairer initial step heuristic
    1. Static methods: use step size provided by user, step `Step` to $1$
1. Evaluate the first derivative for all vertices
    1. If any vertex is stochastic, evaluate its local diffusion matrix and multiply it into the stage equation
        * If any derivative or noise call raises an external error, raise <b>[NDXL_SIM_ERR](api/core.md/#ndxl.core.NDXL_SIM_ERR)</b> internally and return <b>[NDXL_ERR](api/core.md/#ndxl.core.NDXL_ERR)</b>
1. Evaluate the first derivative for all edges
    1. If any edge is stochastic, evaluate its local diffusion matrix and multiply it into the stage equation
        * If any derivative or noise call raises an external error, raise <b>[NDXL_SIM_ERR](api/core.md/#ndxl.core.NDXL_SIM_ERR)</b> internally and return <b>[NDXL_ERR](api/core.md/#ndxl.core.NDXL_ERR)</b>
1. Compute the first Runge-Kutta stage across the whole network
1. Repeat steps 4-6 for the number of Runge-Kutta stages in the method
1. Decide to reject or accept step
    1. Adaptive methods: set `err` to network-wide L2 error norm
        * If `err` is greater than $1$, reject the step and repeat steps 4-7 with smaller step size
        * If `err` is less than $1$, accept step and increment `T` by `h`
    1. Static methods: accept the step and increment `T` by `h`
1. Increment each edge's <b>[time](api/edge.md/#ndxl.edge.edge.time)</b> by `h`, and evaluate its callback (if it has)
1. Increment each vertex's <b>[time](api/vertex.md/#ndxl.vertex.vertex.time)</b> by `h`, and evaluate its callback (if it has)
1. Update step size
    1. Adaptive methods: determine the minimum step size increment between the recommended step size and next <b>[time stop](api/network.md/#ndxl.network.network.simulate)</b>
    1. Static methods: `h` remains fixed
1. Check if simulation is complete
    1. Adaptive methods: if `T` < `Endtime`, repeat steps 4-11, otherwise set <b>[network time](api/network.md/#ndxl.network.network.time)</b> to `Endtime` and return <b>[NDXL_OK](api/core.md/#ndxl.core.NDXL_OK)</b>
    1. Static methods: if `Step` is less than `Steps`, repeat steps 4-11, otherwise set <b>[network time](api/network.md/#ndxl.network.network.time)</b> to `Endtime` and return <b>[NDXL_OK](api/core.md/#ndxl.core.NDXL_OK)</b>

## Simulation Failure
Each network in `NDXL` functions as its own state machine, which has several important consequences for simulations that fail prematurely:

- Changes made to the internal state vector are <b>not</b> reversed
- Vertices, edges, and noise channels that are added, removed, and/or modified during simulation remain in their most up-to-date state
- The network's <b>[network time](api/network.md/#ndxl.network.network.time)</b> still advances to the time before failure

Simulation failure is triggered by an external error in any callback, dynamics, or noise function.
In `C`, these functions have an `int` return value, where any nonzero value is interpreted as an external error.
In `Python`, zero is only returned to these functions if the user-side function runs without raising any errors, otherwise $-1$ is returned.
For example, if the vertex dynamics are defined by

$$
\frac{dx}{dt} = \frac{x}{t},
$$

then at $t=0$ a `ZeroDivisionError` will be raised in `Python`, and $-1$ returned to the `C` function.
`NDXL` then internally raises <b>[NDXL_SIM_ERR](api/core.md/#ndxl.core.NDXL_SIM_ERR)</b>, and the simulation method returns <b>[NDXL_ERR](api/core.md/#ndxl.core.NDXL_ERR)</b>.
`Python` subsequently receives <b>[NDXL_ERR](api/core.md/#ndxl.core.NDXL_ERR)</b> (a nonzero return value from the underlying integration method), and re-raises the error along with a traceback of where the error was initially caught.