bl_info = {
    "name": "3D Creative Workflow - Object Organizer",
    "author": "3D Creative Workflow Tools contributors",
    "version": (0, 1, 0),
    "blender": (3, 6, 0),
    "location": "View3D > Sidebar > Creative Tools",
    "description": "Rename selected objects and organize them into a collection",
    "category": "Object",
}

import uuid
import bpy


def unique_collection_name(base_name):
    """Return a collection name that does not collide with existing names."""
    name = base_name.strip() or "Organized Objects"
    if name not in bpy.data.collections:
        return name

    index = 1
    while f"{name}.{index:03d}" in bpy.data.collections:
        index += 1
    return f"{name}.{index:03d}"


class OBJECT_OT_organize_selected(bpy.types.Operator):
    """Rename selected objects and move them into a new collection"""
    bl_idname = "object.organize_selected_creative_tools"
    bl_label = "Organize Selected Objects"
    bl_options = {"REGISTER", "UNDO"}

    prefix: bpy.props.StringProperty(
        name="Name Prefix",
        description="Prefix for sequential object names",
        default="Object",
    )
    collection_name: bpy.props.StringProperty(
        name="Collection",
        description="Name for the new collection",
        default="Organized Objects",
    )

    @classmethod
    def poll(cls, context):
        return context.mode == "OBJECT" and bool(context.selected_objects)

    def invoke(self, context, event):
        return context.window_manager.invoke_props_dialog(self)

    def execute(self, context):
        objects = list(context.selected_objects)
        prefix = self.prefix.strip() or "Object"
        collection_name = unique_collection_name(self.collection_name)

        # Give selected objects temporary unique names first. This prevents
        # Blender's automatic suffixing when selected objects already use one
        # of the final sequential names.
        temporary_prefix = f"__creative_tmp_{uuid.uuid4().hex}"
        for index, obj in enumerate(objects, start=1):
            obj.name = f"{temporary_prefix}_{index}"

        collection = bpy.data.collections.new(collection_name)
        context.scene.collection.children.link(collection)

        for index, obj in enumerate(objects, start=1):
            obj.name = f"{prefix}_{index:03d}"

            # Link first, then unlink from other collections, preserving the
            # object and its data while moving it into the target collection.
            if collection not in obj.users_collection:
                collection.objects.link(obj)
            for old_collection in list(obj.users_collection):
                if old_collection != collection:
                    old_collection.objects.unlink(obj)

        self.report(
            {"INFO"},
            f"Organized {len(objects)} object(s) in '{collection.name}'",
        )
        return {"FINISHED"}


class VIEW3D_PT_creative_tools_organizer(bpy.types.Panel):
    bl_label = "Object Organizer"
    bl_idname = "VIEW3D_PT_creative_tools_organizer"
    bl_space_type = "VIEW_3D"
    bl_region_type = "UI"
    bl_category = "Creative Tools"

    def draw(self, context):
        layout = self.layout
        layout.label(text="Rename and group selected objects")
        layout.operator(
            OBJECT_OT_organize_selected.bl_idname,
            icon="OUTLINER_COLLECTION",
        )


classes = (
    OBJECT_OT_organize_selected,
    VIEW3D_PT_creative_tools_organizer,
)


def register():
    for cls in classes:
        bpy.utils.register_class(cls)


def unregister():
    for cls in reversed(classes):
        bpy.utils.unregister_class(cls)


if __name__ == "__main__":
    register()
