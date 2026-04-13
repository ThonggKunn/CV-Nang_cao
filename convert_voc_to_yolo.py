import xml.etree.ElementTree as ET
import os
from tqdm import tqdm
# đã run

classes = [
'aeroplane','bicycle','bird','boat','bottle','bus','car','cat','chair',
'cow','diningtable','dog','horse','motorbike','person','pottedplant',
'sheep','sofa','train','tvmonitor'
]

def convert_box(size, box):

    dw = 1./size[0]
    dh = 1./size[1]

    x = (box[0] + box[1]) / 2.0
    y = (box[2] + box[3]) / 2.0

    w = box[1] - box[0]
    h = box[3] - box[2]

    x = x * dw
    w = w * dw
    y = y * dh
    h = h * dh

    return (x,y,w,h)


def convert_annotation(xml_file, out_file):

    tree = ET.parse(xml_file)
    root = tree.getroot()

    size = root.find('size')

    w = int(size.find('width').text)
    h = int(size.find('height').text)

    with open(out_file, "w") as f:

        for obj in root.iter('object'):

            cls = obj.find('name').text

            if cls not in classes:
                continue

            cls_id = classes.index(cls)

            xmlbox = obj.find('bndbox')

            b = (
                float(xmlbox.find('xmin').text),
                float(xmlbox.find('xmax').text),
                float(xmlbox.find('ymin').text),
                float(xmlbox.find('ymax').text)
            )

            bb = convert_box((w,h), b)

            f.write(str(cls_id) + " " + " ".join(map(str,bb)) + '\n')