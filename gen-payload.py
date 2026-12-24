"""Generates installer/gen/payload.wxs from the published app folder.

Component GUIDs are derived from each file's relative path with uuid5, so every
build of the same file set produces the same GUIDs and MSI major upgrades
replace cleanly instead of orphaning components.
"""

import os
import uuid
import xml.etree.ElementTree as ET

PUBLISH = os.path.normpath(os.path.join(os.path.dirname(__file__), "..", "publish"))
OUT = os.path.join(os.path.dirname(__file__), "gen", "payload.wxs")
NS = uuid.UUID("6f1c4a88-2f70-4c3e-9a0b-7d5e1b9c4a37")
EXCLUDE = (".pdb",)

SCHEMA = "http://wixtoolset.org/schemas/v4/wxs"
ET.register_namespace("", SCHEMA)


def q(tag):
    return "{%s}%s" % (SCHEMA, tag)


def ident(prefix, index):
    return "%s%04d" % (prefix, index)


def rel(p):
    return os.path.relpath(p, PUBLISH).replace("\\", "/")


files = []
for root, dirs, names in os.walk(PUBLISH):
    dirs.sort()
    for name in sorted(names):
        if name.lower().endswith(EXCLUDE):
            continue
        files.append(rel(os.path.join(root, name)))

subdirs = sorted({f.split("/")[0] for f in files if "/" in f})

wix = ET.Element(q("Wix"))

std = ET.SubElement(wix, q("Fragment"))
progfiles = ET.SubElement(std, q("StandardDirectory"), Id="ProgramFiles64Folder")
install = ET.SubElement(progfiles, q("Directory"), Id="INSTALLFOLDER", Name="NetSentinel")

group = ET.SubElement(ET.SubElement(wix, q("Fragment")), q("ComponentGroup"), Id="AppPayload")

dir_nodes = {"": install}
dir_ids = {"": "INSTALLFOLDER"}
for i, sub in enumerate(subdirs, 1):
    did = ident("d", i)
    dir_nodes[sub] = ET.SubElement(install, q("Directory"), Id=did, Name=sub)
    dir_ids[sub] = did

for i, path in enumerate(files, 1):
    folder = os.path.dirname(path)
    component_id = ident("f", i)
    comp = ET.SubElement(dir_nodes.get(folder, install), q("Component"),
                         Id=component_id, Guid="{%s}" % str(uuid.uuid5(NS, path)).upper())
    ET.SubElement(comp, q("File"), Source="$(var.PublishDir)/" + path)
    ET.SubElement(group, q("ComponentRef"), Id=component_id)

tree = ET.ElementTree(wix)
ET.indent(tree, space="  ")
os.makedirs(os.path.dirname(OUT), exist_ok=True)
tree.write(OUT, encoding="utf-8", xml_declaration=True)
print("%s: %d files, %d subdirectories, %d components" % (OUT, len(files), len(subdirs), len(files)))
