from PIL import Image

def fit_into_box(img, box_w, box_h, bg_color=(255, 255, 255)):
    img = img.copy()
    img.thumbnail((box_w, box_h))  # keep aspect ratio

    canvas = Image.new("RGB", (box_w, box_h), bg_color)
    x = (box_w - img.width) // 2
    y = (box_h - img.height) // 2
    canvas.paste(img, (x, y))
    return canvas

# Load images
front = Image.open("baseExamples/porsche_cup/front.png")
left_side = Image.open("baseExamples/porsche_cup/left_side.png")
right_side = Image.open("baseExamples/porsche_cup/right_side.png")
back = Image.open("baseExamples/porsche_cup/back.png")
top = Image.open("baseExamples/porsche_cup/top.png")

# Fit into boxes
front_box = fit_into_box(front, 512, 512)
top_box = fit_into_box(top, 512, 1024)

left_box = fit_into_box(left_side, 1024, 512)
right_box = fit_into_box(right_side, 1024, 512)
back_box = fit_into_box(back, 1024, 512)

# Create canvas
canvas = Image.new("RGB", (1536, 1536), (255, 255, 255))

# LEFT COLUMN
canvas.paste(front_box, (0, 0))        # front
canvas.paste(top_box, (0, 512))        # top (tall)

# RIGHT COLUMN
canvas.paste(left_box, (512, 0))       # left side
canvas.paste(right_box, (512, 512))    # right side
canvas.paste(back_box, (512, 1024))    # back

# Save
canvas.save("combined.png")