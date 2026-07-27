
from src.data_generator import *
from src.baseline import static_policy
from src.digital_twin import DigitalTwin
from src.agent import twin_agent
from src.evaluation import evaluate

state=generate_state()
tasks=generate_tasks()

twin=DigitalTwin(state)
print('baseline',evaluate(static_policy(tasks)))
print('agent',evaluate(twin_agent(tasks,twin.update())))
