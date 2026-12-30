extends Node3D
const Race = preload("res://race.gd")
var run = Race.new()
var car: Node3D
var cam := Camera3D.new()
var hud := Label.new()
func block(at: Vector3, size: Vector3, color: Color, parent: Node3D = self):
    var b := MeshInstance3D.new()
    b.mesh = BoxMesh.new()
    b.mesh.size = size
    var mat := StandardMaterial3D.new()
    mat.albedo_color = color
    b.material_override = mat
    parent.add_child(b)
    b.position = at
func _ready():
    car = Node3D.new()
    add_child(car)
    block(Vector3(0,.56,0),Vector3(1.84,.62,3.5),Color("f44317"),car)
    block(Vector3(0,1,.22),Vector3(1.54,.57,1.88),Color("12304a"),car)
    block(Vector3(0,1.32,.22),Vector3(1.62,.1,1.94),Color("ffa413"),car)
    for side in [-1,1]:
        block(Vector3(.62*side,.7,1.76),Vector3(.48,.18,.07),Color("ffe684"),car)
        for axle in [-1,1]:
            block(Vector3(side*.93,.35,axle*1.12),Vector3(.29,.7,.62),Color("101927"),car)
    add_child(cam)
    cam.rotation.x = -0.31
    var env := Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color("86bddf")
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color("dcecff")
    cam.environment = env
    var sun := DirectionalLight3D.new()
    sun.rotation_degrees = Vector3(-48,-32,0)
    sun.shadow_enabled = true
    add_child(sun)
    block(Vector3(0,-0.16,-240),Vector3(90,0.3,560),Color("edf6ff"))
    block(Vector3(0,-0.10,-240),Vector3(18,0.2,560),Color("94b5ce"))
    for i in range(run.COUNT):
        for side in [-1,1]:
            var p := Vector3(run.center(i)+side*run.WIDTH*0.5,1,-24*(i+1))
            block(p,Vector3(.14,2,.14),Color("112542"))
            block(p+Vector3(side*.6,.72,0),Vector3(1.2,.6,.1),Color("ff4814"))
    for i in range(105):
        for side in [-1,1]:
            var tree := MeshInstance3D.new()
            tree.mesh = CylinderMesh.new()
            tree.mesh.top_radius = 0
            tree.mesh.bottom_radius = 1.9
            tree.mesh.height = 5+i%4
            var pine := StandardMaterial3D.new()
            pine.albedo_color = Color("174353")
            tree.material_override = pine
            add_child(tree)
            tree.position = Vector3(side*(12+i%3),2,-5*i)
    add_child(hud)
    hud.position = Vector2(26,20)
    hud.add_theme_font_size_override("font_size",26)
    hud.add_theme_color_override("font_color",Color("102238"))
    if "--test" in OS.get_cmdline_user_args():
        var test := Race.new()
        var miss := Race.new()
        for i in range(7200):
            if test.passed == test.COUNT:
                break
            test.step(signf(test.center(test.passed)-test.x),1.0/60)
            miss.step(0,1.0/60)
        var end_score: int = test.score
        test.step(1,1.0/60)
        var edge := Race.new()
        edge.x = edge.center(0) - edge.WIDTH * .5
        edge.distance = 24
        edge.step(0,1.0/60)
        var outside := Race.new()
        outside.x = outside.center(0) - outside.WIDTH * .5 - .01
        outside.distance = 24
        outside.step(0,1.0/60)
        if edge.score == 1 and outside.score == 0 and end_score == test.score and test.score == test.COUNT and miss.passed == test.COUNT and miss.score == (test.COUNT if test.WIDTH>=6 else 0) and car.find_children("*","MeshInstance3D",true,false).size() >= 9:
            print("RALLY_OK score=",test.score," straight=",miss.score)
            get_tree().quit()
        else:
            get_tree().quit(1)
func _physics_process(dt):
    if Input.is_action_just_pressed("ui_accept") or Input.is_key_pressed(KEY_R):
        run = Race.new()
    run.step(Input.get_axis("ui_left","ui_right"),dt)
    car.position = Vector3(run.x,0,-run.distance)
    cam.position = car.position+Vector3(-run.x*.32,4.6,9)
    hud.text = "FROST LINE    %d / %d    |    %d km/h    |    %s" % [run.score,run.COUNT,run.SPEED*3.6,"FINISH   R · Retry" if run.passed==run.COUNT else "←  →    Steer"]
