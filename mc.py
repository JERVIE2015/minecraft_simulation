from ursina import *
from ursina.prefabs.first_person_controller import FirstPersonController
from perlin_noise import PerlinNoise
import easygui

a=int(easygui.enterbox('种子，只能数字'))
app = Ursina()
grass_texture=load_texture('grass_block.png')
stone_texture=load_texture('stone_block.png')
brick_texture=load_texture('brick_block.png')
dirt_texture=load_texture('dirt_block.png')
sky_texture=load_texture('skybox.png')
arm_texture=load_texture('arm_texture.png')
punch_sound=Audio('punch_sound.wav',loop=False,autoplay=False)
block_pick=1

scene.fog_color=color.white
scene.fog_density=0.03

def input(key):
    if key=='escape':
        quit()

def update():
    global block_pick
    if held_keys['1']:block_pick=1
    if held_keys['2']:block_pick=2
    if held_keys['3']:block_pick=3
    if held_keys['4']:block_pick=4
    
    if held_keys['left mouse'] or held_keys['right mouse']:
        hand.active()
    else:
        hand.passive()

class Block(Button):
    def __init__ (self,position=(0,0,0),texture=grass_texture):
        super().__init__(
            parent=scene,
            position=position,
            model='block.obj',
            origin_y=0.5,
            texture=texture,
            color=color.color(0,0,random.uniform(0.9,1)),
            scale=0.5,
            )
    def input(self,key):
        if self.hovered:
            if key== 'left mouse down':
                punch_sound.play()
                if block_pick==1:
                    block=Block(position=self.position+mouse.normal,texture=grass_texture)
                if block_pick==2:
                    block=Block(position=self.position+mouse.normal,texture=stone_texture)
                if block_pick==3:
                    block=Block(position=self.position+mouse.normal,texture=brick_texture)
                if block_pick==4:
                    block=Block(position=self.position+mouse.normal,texture=dirt_texture)


            if key== 'right mouse down':
                punch_sound.play()
                destroy(self)

class Sky(Entity):
    def __init__(self):
        super().__init__(
            parent=scene,
            model='sphere',
            texture=sky_texture,
            scale=150,
            double_sided=True
        )

class Hand(Entity):
    def __init__(self):
        super().__init__(
            parent=camera.ui,
            model='arm',
            texture=arm_texture,
            scale=0.2,
            rotation=Vec3(150,-10,0),
            position=Vec2(0.4,-0.6)
        )
    def active(self):
        self.position=Vec2(0.3,-0.5)

    def passive(self):
        self.position=Vec2(0.4,-0.6)

nosie=PerlinNoise(octaves=3,seed=a)
scale=24

for z in range(30):
    for x in range(30):
        y=floor(nosie([x/scale,z/scale])*8)
        block=Block(position=(x,y,z))
        
        for i in range(-3,y):
           block = Block(position=(x,i,z),texture=dirt_texture)



player=FirstPersonController()
sky=Sky()
hand=Hand()

app.run()