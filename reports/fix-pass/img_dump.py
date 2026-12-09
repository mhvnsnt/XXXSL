import bpy
for im in bpy.data.images:
    print('IMG', repr(im.name), 'size', tuple(im.size), 'has_data', im.has_data,
          'packed', im.packed_file is not None, 'path', im.filepath)
