import imageio.v3 as iio
from PIL import Image
import numpy as np

filenames = ['photo_dog.png', 'photo_dog1.png', 'photo_dog2.png']
images = []

# Đọc kích thước của ảnh đầu tiên
base_image = Image.open(filenames[0])
base_size = base_image.size

for filename in filenames:
    img = Image.open(filename).resize(base_size)
    images.append(np.array(img))  # Chuyển sang mảng numpy

iio.imwrite('shiba.gif', images, duration=500, loop=0)