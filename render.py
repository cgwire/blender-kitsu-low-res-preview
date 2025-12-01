import bpy

cube = bpy.data.objects["Cube"]
scene = bpy.context.scene

for frame, angle in [(1, 0), (12, 1.57), (24, 3.14), (36, 4.71), (48, 6.28)]:
    scene.frame_set(frame)
    cube.rotation_euler[2] = angle  # rotate around Z axis
    cube.keyframe_insert(data_path="rotation_euler", index=2)

scene.render.engine = "BLENDER_EEVEE"

scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.resolution_percentage = 100

scene.render.fps = 24
scene.frame_start = 1
scene.frame_end = 60

scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"  # container
scene.render.ffmpeg.codec = "H264"

scene.render.filepath = "//preview.mp4"

bpy.ops.render.render(animation=True)
