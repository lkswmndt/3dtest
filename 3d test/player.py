from panda3d.core import NodePath, ClockObject
from direct.task import Task

class Player:
    def __init__(self, base, model_path):
        self.base = base
        self.clock = ClockObject.getGlobalClock()
        
        # 1. Create a master node for the player
        self.player_node = NodePath("PlayerNode")
        self.player_node.reparentTo(self.base.render)
        self.player_node.setPos(0, 0, 0)

        # 2. Load the character mesh
        try:
            self.player_mesh = self.base.loader.loadModel(model_path)
            self.player_mesh.reparentTo(self.player_node)
            self.player_mesh.setColor(0.2, 0.6, 1.0, 1.0) 
            
            # ROTATION FIXED FOR THIS SPECIFIC MESH:
            self.player_mesh.setH(180)    # Face forward
            self.player_mesh.setP(90)  # Tilt up 90 degrees from his side onto his feet
            self.player_mesh.setR(0)    # Keep torso straight
            
            # SCALE FIXED: Shrink him from a skyscraper down to a normal human size!
            # We are making him 0.05 (5%) of his original giant size.
            self.player_mesh.setScale(0.1) 
            
        except Exception as e:
            print(f"-> Error inside player.py loading mesh: {e}")

        # 3. Attach camera behind the player node
        self.base.disableMouse()
        self.base.camera.reparentTo(self.player_node)
        
        # Camera adjustments to look at a normal human-sized character
        self.base.camera.setPos(0, -8, 1.5)
        self.base.camera.setP(10)

        # 4. Input Tracking
        self.keys = {"forward": False, "backward": False, "left": False, "right": False}
        
        self.base.accept("w", self.set_key, ["forward", True])
        self.base.accept("s", self.set_key, ["backward", True])
        self.base.accept("a", self.set_key, ["left", True])
        self.base.accept("d", self.set_key, ["right", True])
        
        self.base.accept("w-up", self.set_key, ["forward", False])
        self.base.accept("s-up", self.set_key, ["backward", False])
        self.base.accept("a-up", self.set_key, ["left", False])
        self.base.accept("d-up", self.set_key, ["right", False])

        self.move_speed = 10.0
        self.turn_speed = 120.0

        # Start the update loop
        self.base.taskMgr.add(self.update, "PlayerUpdateTask")

    def set_key(self, key, value):
        self.keys[key] = value

    def update(self, task):
        dt = self.clock.getDt()

        if self.keys["left"]:
            self.player_node.setH(self.player_node.getH() + self.turn_speed * dt)
        if self.keys["right"]:
            self.player_node.setH(self.player_node.getH() - self.turn_speed * dt)
        if self.keys["forward"]:
            self.player_node.setY(self.player_node, self.move_speed * dt)
        if self.keys["backward"]:
            self.player_node.setY(self.player_node, -self.move_speed * dt)

        return Task.cont