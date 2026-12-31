extends Node
# DroneFlames PC • 简体中文补充 • YunShan_You（悠云山）
# Display translations only. No changes to map objects or game files.

const SUPPORTED := "0.42.13.11"
const REVISION := "1.0.0"

class ChineseDisplay:
    extends Translation
    var labels: Dictionary
    var units: Dictionary
    var names: Dictionary
    var words := RegEx.create_from_string("(?:(?:new|port|fort|lake|val di|monte|novyy|новый) )?[a-zа-яё]+(?:-[a-zа-яё]+)*(?: city)?")
    var chinese := RegEx.create_from_string("[\u3400-\u9fff]")
    var foreign := RegEx.create_from_string("[A-Za-zА-Яа-яЁё]")
    # A literal percentage in a news item is not a placeholder.
    var ignore := RegEx.create_from_string("://|[@\\\\_{}]|\\[[a-zA-Z]+=|%[-+ 0-9.]*[a-zA-Z(]|[A-Za-z]:/|(?:^|[a-zA-Z])/+[a-zA-Z]")
    var needless_suffix := RegEx.create_from_string("^国(?=的|是|已|现|正|向|发生|人民|当局|官员|企业|建筑股|提议|军队|军中|在壮大|经济|宣布|控制|拒绝|要求|扩张|成为|派出|开始|再次|发动|遭到|提出|加入|发出|与|和|决定|占领|拥有|取得|失去|签署|政府|外交部|海军部|首都|陆军|海军|空军|居民|球迷|代表|边境|附近|城市|运输|工厂|遭遇|[，。！？、])")
    var chinese_news := RegEx.create_from_string("^本台从|^破坏带横贯|接续：|实施了禁运：|拒绝：看不到好处|这个世界的第一条前线|在挖壕。|市场第一次见识到|正在推进正向|终于展现出性格了|拒绝了要求 — 战争|我们将获得：|亚国|拒绝：利益|首都举行支持集会|历史性而令人不安的一天|成为核国家|控制着全世界|正在播出的是|选举后|新上院|气象部门记录到|^空空 [0-9]+/|分舰队«|解散«|农场：粮食：廉价收入|首都——|在挖壕|正在试图创造世界纪录|提议贸易伙伴关系|长期贸易协定|市的居民正试图|带旋转的雷暴锋面")
    var context_terms: Dictionary
    var fragments: Dictionary
    var handles := {}
    var known_names := {}

    func configure(data: Dictionary) -> void:
        for translated in names.values():
            known_names[translated] = true
        labels = data.get("labels",{})
        units = data.get("units",{})
        context_terms = data.get("contextTerms",{})
        fragments = data.get("fragments",{})
        # Offline media creates nicknames as noun + adjective. Restrict changes
        # to exact combinations of known names. Preserve any numeric ID or tag.
        var nick: Dictionary = data.get("nicknames",{})
        var prefix: Dictionary = nick.get("prefix",{})
        for role in nick.get("roles",[]):
            for suffix in prefix:
                handles[role + suffix] = prefix[suffix] + role

    func lookup(source: String) -> String:
        var lower := source.to_lower()
        return units.get(lower,names.get(lower,""))

    # Fresh news can already contain Chinese place names, while loaded news
    # can contain the Latin or Cyrillic forms. Use the same rules for both.
    func country_names(text: String) -> String:
        var pos := text.find("亚国")
        while pos >= 0:
            var found := false
            for size in range(4,6):
                if pos + 1 >= size and known_names.has(text.substr(pos + 1 - size,size)):
                    found = true
                    break
            if found:
                var rest := text.substr(pos + 2)
                var end := rest.find("市")
                if end > 0 and end <= 12 and known_names.has(rest.left(end)):
                    text = text.substr(0,pos+1) + "的" + rest
                elif needless_suffix.search("国" + rest) != null:
                    text = text.substr(0,pos+1) + rest
            pos = text.find("亚国",pos + 1)
        return text

    func _get_message(src_message: StringName, _context: StringName) -> StringName:
        var text := String(src_message)
        if text.length() < 2 or text.length() > 1200:
            return &""
        if labels.has(text):
            return StringName(labels[text])
        if handles.has(text):
            return StringName(handles[text])
        var mixed := foreign.search(text) != null
        if not mixed and not "\n" in text and chinese_news.search(text) == null:
            return &""
        if ignore.search(text) != null:
            return &""
        var single := lookup(text)
        if not single.is_empty():
            return StringName(single)
        # Leave the base game's translated full sentences alone.
        var has_han := chinese.search(text) != null
        if not has_han and not (" · " in text or "«" in text or "\"" in text or " → " in text):
            return &""
        var orig := text
        # PC help panels combine several independently localized lines.
        if "\n" in text and has_han:
            var lines := text.split("\n")
            for i in lines.size():
                lines[i] = labels.get(lines[i],lines[i])
            text = "\n".join(lines)
        if has_han:
            if text.begins_with("接续："):
                var quoted := text.substr(3)
                text = "相关新闻：" + str(labels.get(quoted,quoted))
            if text.begins_with("我们将获得：") and "城市：" in text:
                text = text.replace(", ","、").replace("同意几率： ","同意几率：")
            for key in fragments:
                if key in text:
                    text = text.replace(key,fragments[key])
        # Normalize case before matching. Some Windows builds of the engine
        # only honor case-insensitive ranges for ASCII in regular expressions.
        var lower := text.to_lower()
        var out := ""
        var at := 0
        if mixed:
            for hit in words.search_all(lower):
                var part := hit.get_string()
                var cn := lookup(part)
                if cn.is_empty() and has_han:
                    cn = context_terms.get(part,"")
                if cn.is_empty():
                    continue
                out += text.substr(at,hit.get_start()-at) + cn
                at = hit.get_end()
        out += text.substr(at)
        if "亚国" in out:
            out = country_names(out)
        if out.begins_with("空空 ") and "/" in out and out.substr(3,1).is_valid_int():
            out = "空空导弹 " + out.substr(3)
        if out.begins_with("分舰队«") and "»已创建：" in out:
            out = "已创建“" + out.substr(4).replace("»已创建：","”，共")
        if out.begins_with("解散«") and out.ends_with("»？"):
            out = "解散“" + out.substr(3).trim_suffix("»？") + "”？"
        if out.begins_with("灾害波及") and "周边地区" in out:
            var place := out.trim_prefix("灾害波及").split("周边地区",true,1)[0]
            for size in range(4,6):
                if known_names.has(place.left(size)) and known_names.has(place.substr(size)):
                    out = out.replace(place, place.left(size) + "的" + place.substr(size))
                    break
        if out.begins_with("历史性而令人不安的一天：世界上首次爆发战争。") and "。目前仍保持中立的有" in out:
            var parties := out.trim_prefix("历史性而令人不安的一天：世界上首次爆发战争。").split("。目前仍保持中立的有",true,1)
            var rivals := parties[0].split("对",true,1)
            if rivals.size() == 2:
                out = rivals[0] + "与" + rivals[1] + "爆发了本局首场战争。目前仍有" + parties[1].replace(" 个国家。","个国家保持中立。")
        if "首都举行支持集会" in out:
            var city_end := out.find("首都举行支持集会")
            if city_end > 0 and known_names.has(out.left(city_end)):
                out = "首都" + out.left(city_end) + out.substr(city_end + 2)
        if "成为拥核国家。 " in out:
            var components := out.split("成为拥核国家。 ",true,1)
            var repeated := components[0] + "现在拥有核武器。"
            var follow := components[1].trim_prefix(repeated)
            if follow.begins_with(components[0] + "的这一进展"):
                follow = follow.trim_prefix(components[0] + "的")
            elif follow.begins_with(components[0] + "大步向前。"):
                follow = follow.trim_prefix(components[0] + "大步向前。")
            out = components[0] + "成为拥核国家。" + follow
        if out == orig:
            return &""
        return StringName(out)


var book: ChineseDisplay
var loc: Object
var last_count := -1
var live := false
var tick := 0.0
var restored := {}
var controls := {}

func read_table(path: String) -> Dictionary:
    if not FileAccess.file_exists(path):
        return {}
    var obj: Variant = JSON.parse_string(FileAccess.get_file_as_string(path))
    return obj if obj is Dictionary else {}

func _ready() -> void:
    set_process(false)
    var bin := OS.get_executable_path().get_base_dir()
    var info := read_table(bin.get_base_dir().path_join("version_info.json"))
    if info.get("version","") != SUPPORTED:
        push_warning("[DFZH] Unsupported PC build. Supplement disabled.")
        return
    var dir := bin.path_join("dfzh_ui")
    var data := read_table(dir.path_join("zh.json"))
    book = ChineseDisplay.new()
    book.locale = "zh"
    book.names = read_table(dir.path_join("names.json"))
    book.configure(data)
    if book.names.is_empty() or book.labels.is_empty() or book.units.is_empty():
        push_warning("[DFZH] Incomplete data. Supplement disabled.")
        return
    process_mode = Node.PROCESS_MODE_ALWAYS
    if Engine.has_singleton("Loc"):
        loc = Engine.get_singleton("Loc")
    call_deferred("_start")

func _start() -> void:
    set_process(true)
    refresh()

func _process(delta: float) -> void:
    tick += delta
    if tick >= 0.18:
        tick = 0.0
        refresh()

func refresh() -> void:
    var language := TranslationServer.get_locale()
    if is_instance_valid(loc) and loc.has_method("cur"):
        language = str(loc.call("cur"))
    var chinese := language == "zh" or language.begins_with("zh_")
    if live != chinese:
        live = chinese
        if live:
            TranslationServer.add_translation(book)
            get_tree().node_added.connect(on_child)
            scan(get_tree().root)
            print("[DFZH] ",REVISION," • zh • ",book.labels.size()," labels, ",book.names.size()," spellings")
        else:
            detach()
    if live:
        localize_map()

# Several desktop controls deliberately opt out of automatic translation.
# Only opt recognized UI captions back in. Never set the text property.
func on_child(child: Node) -> void:
    if child is Label or child is Button:
        call_deferred("caption",weakref(child))

func scan(parent: Node) -> void:
    on_child(parent)
    for child in parent.get_children():
        scan(child)

func caption(ref: WeakRef) -> void:
    var item: Variant = ref.get_ref()
    if not live or not is_instance_valid(item) or not item.is_inside_tree():
        return
    if item.can_auto_translate():
        return
    var raw := String(item.text)
    if not book.labels.has(raw):
        # Event history opts out of translation even for localized notifications.
        # Restrict opt-in to composed game labels with a verified substitution.
        if not item is Label or not (" → " in raw or "：" in raw or " · " in raw or "正在推进正向" in raw):
            return
        if String(book._get_message(raw,&"")).is_empty():
            return
    var id: int = item.get_instance_id()
    if not controls.has(id):
        controls[id] = [ref,item.auto_translate_mode]
        item.tree_exiting.connect(drop_control.bind(id),CONNECT_ONE_SHOT)
    item.auto_translate_mode = Node.AUTO_TRANSLATE_MODE_ALWAYS

func drop_control(id: int) -> void:
    controls.erase(id)

# The PC build uses an in-memory transliteration dictionary to draw map names.
# Only substitute display entries with known Chinese equivalents.
func localize_map() -> void:
    if not is_instance_valid(loc) or not ("_names" in loc):
        return
    var display: Variant = loc.get("_names")
    if not display is Dictionary or display.is_read_only() or display.size() == last_count:
        return
    if display.is_empty():
        restored.clear()
    for key in display.keys():
        if not key is String or not display[key] is String:
            continue
        var cn := book.lookup(key)
        if cn.is_empty() and ("«" in key or "\"" in key or "\"" in display[key]):
            cn = String(book._get_message(display[key],&""))
            if cn.is_empty():
                cn = String(book._get_message(key,&""))
        if cn.is_empty() or display[key] == cn or book.chinese.search(display[key]) != null:
            continue
        restored[key] = [display[key],cn]
        display[key] = cn
    last_count = display.size()

func detach() -> void:
    if get_tree().node_added.is_connected(on_child):
        get_tree().node_added.disconnect(on_child)
    for pair in controls.values():
        var item: Variant = pair[0].get_ref()
        if is_instance_valid(item) and item.auto_translate_mode == Node.AUTO_TRANSLATE_MODE_ALWAYS:
            item.auto_translate_mode = pair[1]
    controls.clear()
    if is_instance_valid(loc) and "_names" in loc:
        var display: Variant = loc.get("_names")
        if display is Dictionary and not display.is_read_only():
            for key in restored:
                if display.get(key) == restored[key][1]:
                    display[key] = restored[key][0]
    restored.clear()
    last_count = -1
    TranslationServer.remove_translation(book)

func _exit_tree() -> void:
    # Unregister the scripted translation while the scene and language VM are live.
    set_process(false)
    if live:
        live = false
        detach()
    loc = null
    book = null
