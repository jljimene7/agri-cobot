#dependencies
import mujoco
import mujoco.viewer
import time
import os

# 1. Load the model 
# using absolute path to avoid confusion
curr_dir = os.path.dirname(__file__)
model_path = os.path.join(curr_dir, "scene.xml")
model = mujoco.MjModel.from_xml_path(model_path)
data = mujoco.MjData(model)

# 2. Launch the Interactive Viewer
# this allows you to use your mouse to interact with the robot
print("Launching Agri-Cobot Simulation")

with mujoco.viewer.launch_passive(model,data) as viewer:
    # close the viewer by closing the window
    while viewer.is_running():
        step_start = time.time()

        # step the physics
        mujoco.mj_step(model, data)

        # sync the viewer with the data
        viewer.sync()

        # maintain real-time speed (~60fps)
        time_until_next_step = model.opt.timestep -(time.time() - step_start)
        if time_until_next_step > 0:
            time.sleep(time_until_next_step)