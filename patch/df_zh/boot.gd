extends "res://core/user_data_migration.gd"
# Loaded first through Godot's project override. Original migration remains active.
var _zh_ok := false

func _init() -> void:
	var folder := OS.get_executable_path().get_base_dir()
	var meta_file := folder.path_join("version_info.json")
	if not FileAccess.file_exists(meta_file):
		return
	var info: Variant = JSON.parse_string(FileAccess.get_file_as_string(meta_file))
	if not (info is Dictionary) or info.get("version", "") != "0.33.5.41":
		push_warning("[简中] 游戏已更新，本补丁只适配 PC 0.33.5.41，已跳过加载。")
		return
	var path := folder.path_join("df_zh/texts.zip")
	if FileAccess.file_exists(path):
		_zh_ok = ProjectSettings.load_resource_pack(path)
	if not _zh_ok:
		push_warning("[简中] 未找到语言资源，将继续使用游戏原有语言。")

func _ready() -> void:
	super._ready()
	if _zh_ok:
		var helper := load("res://df_zh/ui_zh.gd") as GDScript
		if helper != null and helper.can_instantiate():
			add_child(helper.new())
