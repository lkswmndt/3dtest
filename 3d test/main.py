from direct.showbase.ShowBase import ShowBase
from panda3d.core import WindowProperties, AmbientLight, DirectionalLight, CardMaker
import gltf       
from player import Player

class TownGame(ShowBase):
    def __init__(self):
        super().__init__()
        
        # 1. Window Setup
        properties = WindowProperties()
        properties.setTitle("My Cozy 3D Neighborhood")
        properties.setSize(800, 600) 
        self.win.requestProperties(properties)

        self.setBackgroundColor(0.53, 0.81, 0.92, 1.0)

        # 2. Road/Asphalt Surface (A long strip for our street)
        cm = CardMaker('ground')
        cm.setFrame(-200, 200, -200, 200)
        self.ground = self.render.attachNewNode(cm.generate())
        self.ground.lookAt(0, 0, -1) 
        self.ground.setColor(0.3, 0.65, 0.3, 1) # Asphalt Gray

        # 3. Quick Global Lighting
        alight = AmbientLight('alight')
        alight.setColor((0.65, 0.65, 0.65, 1))
        self.render.setLight(self.render.attachNewNode(alight))

        dlight = DirectionalLight('dlight')
        dlight.setColor((0.95, 0.9, 0.8, 1))
        dlnp = self.render.attachNewNode(dlight)
        dlnp.setHpr(45, -30, 0)
        self.render.setLight(dlnp)

        # 4. FIXED NEIGHBORHOOD STREET LAYOUT
        # Left side of the street houses
        left_houses = ["models/building-type-a.glb", "models/building-type-b.glb", "models/building-type-c.glb"]
        # Right side of the street houses
        right_houses = ["models/building-type-c.glb", "models/building-type-a.glb", "models/building-type-b.glb"]

        print("-> Spawning suburban neighborhood blocks...")

        # Spawn Left Row (Facing Right toward the street)
        for i, model_path in enumerate(left_houses):
            try:
                house = self.loader.loadModel(model_path)
                house.reparentTo(self.render)
                house.setPos(-35, (i * 45) - 20, 0) # Line them up along the Y axis
                house.setH(90)                      # Rotate to face the street center
                house.setScale(9.0)                 # Your perfect door scale!
            except Exception as e:
                print(f"Error loading left house {i}: {e}")

        # Spawn Right Row (Facing Left toward the street)
        for i, model_path in enumerate(right_houses):
            try:
                house = self.loader.loadModel(model_path)
                house.reparentTo(self.render)
                house.setPos(35, (i * 45) - 20, 0)  # Line them up parallel on the other side
                house.setH(-90)                     # Rotate to face opposite street side
                house.setScale(9.0)                 # Your perfect door scale!
            except Exception as e:
                print(f"Error loading right house {i}: {e}")

        print("-> Neighborhood blocks created!")

        # 5. Spawn your Player safely in the middle of the street road
        try:
            self.player = Player(self, "models/FinalBaseMesh.obj")
            print("-> Player spawned successfully!")
        except Exception as e:
            print(f"-> Error spawning player: {e}")

if __name__ == "__main__":
    game = TownGame()
    game.run()