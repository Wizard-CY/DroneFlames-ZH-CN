// DroneFlames Launcher 1.1.20 · 简体中文界面安装和还原
// 原作 SNAIPIX STUDIO · PC 移植 @droneflamesmod · 汉化 YunShan_You（悠云山）
// Build instructions and attribution are included with the patch. No network calls.
using System;
using System.Collections.Generic;
using System.Diagnostics;
using System.Drawing;
using System.IO;
using System.Reflection;
using System.Security.Cryptography;
using System.Text;
using System.Web.Script.Serialization;
using System.Windows.Forms;
using Map = System.Collections.Generic.Dictionary<string, object>;

[assembly: AssemblyTitle("DroneFlames Launcher 简中补丁")]
[assembly: AssemblyDescription("用于 1.1.20 的社区外观补丁")]
[assembly: AssemblyCompany("YunShan_You")]
[assembly: AssemblyProduct("DroneFlames-ZH-CN")]
[assembly: AssemblyVersion("2.0.0.0")]

namespace DroneFlamesZH
{
    // Keep the original byte representation of every unrelated preference. Never
    // write a full config backup or include the contents of a setting in an error.
    internal static class Appearance
    {
        const string Labels = "mcp_element_overrides";
        const string Style = "mcp_custom_css";
        static readonly UTF8Encoding Utf8 = new UTF8Encoding(false, true);
        static readonly JavaScriptSerializer Json = new JavaScriptSerializer {
            MaxJsonLength = 8 * 1024 * 1024
        };

        class Span
        {
            internal int Start, End;
            internal string Text;
        }

        static void Require(bool ok)
        {
            if (!ok) throw new InvalidDataException("外观设置格式不符合预期，请先用原启动器检查设置。");
        }

        static void Spaces(string s, ref int p)
        {
            while (p < s.Length && Char.IsWhiteSpace(s[p])) p++;
        }

        static void Quoted(string s, ref int p)
        {
            Require(p < s.Length && s[p] == '"');
            for (p++; p < s.Length; p++) {
                if (s[p] == '\\') p++;
                else if (s[p] == '"') { p++; return; }
            }
            Require(false);
        }

        // Only top-level keys are editable. Nested objects, escaped quotes, arrays
        // and literal strings that look like keys must round-trip verbatim.
        static Dictionary<string, Span> Fields(string s)
        {
            var result = new Dictionary<string, Span>(StringComparer.Ordinal);
            var parsed = Json.DeserializeObject(s) as Map;
            Require(parsed != null);
            int p = 0;
            Spaces(s, ref p);
            Require(s[p++] == '{');
            for (;;) {
                Spaces(s, ref p);
                if (s[p] == '}') break;
                int keyStart = p;
                Quoted(s, ref p);
                string key = Json.Deserialize<string>(s.Substring(keyStart, p - keyStart));
                Require(!result.ContainsKey(key));
                Spaces(s, ref p);
                Require(s[p++] == ':');
                Spaces(s, ref p);
                int start = p, depth = 0;
                while (p < s.Length) {
                    char c = s[p];
                    if (c == '"') { Quoted(s, ref p); continue; }
                    if (depth == 0 && (c == ',' || c == '}')) break;
                    if (c == '{' || c == '[') depth++;
                    if (c == '}' || c == ']') depth--;
                    Require(depth >= 0);
                    p++;
                }
                Require(p < s.Length && depth == 0);
                int end = p;
                while (end > start && Char.IsWhiteSpace(s[end - 1])) end--;
                Require(end > start);
                result.Add(key, new Span { Start = start, End = end, Text = s.Substring(start, end - start) });
                if (s[p] == '}') break;
                Require(s[p++] == ',');
            }
            Require(parsed.Count == result.Count);
            return result;
        }

        static object Value(Dictionary<string, Span> d, string k)
        {
            return d.ContainsKey(k) ? Json.DeserializeObject(d[k].Text) : null;
        }

        static bool Same(object a, object b)
        {
            var left = a as Map;
            var right = b as Map;
            if (left == null || right == null) return Object.Equals(a, b);
            if (left.Count != right.Count) return false;
            foreach (var pair in left) {
                object value;
                if (!right.TryGetValue(pair.Key, out value) || !Same(pair.Value, value)) return false;
            }
            return true;
        }

        static string SetField(string s, string key, string value)
        {
            var fields = Fields(s);
            Span previous;
            if (fields.TryGetValue(key, out previous))
                return s.Substring(0, previous.Start) + value + s.Substring(previous.End);
            int pos = s.LastIndexOf('}');
            return s.Insert(pos, (fields.Count == 0 ? "" : ",") + Json.Serialize(key) + ":" + value);
        }

        internal static byte[] Edit(byte[] before, byte[] layer, bool install)
        {
            string body = Utf8.GetString(before);
            bool bom = body.StartsWith("\uFEFF", StringComparison.Ordinal);
            if (bom) body = body.Substring(1);
            var original = Fields(body);
            var package = Fields(Utf8.GetString(layer).TrimStart('\uFEFF'));
            Require(package.Count == 2 && package.ContainsKey(Labels) && package.ContainsKey(Style));
            object css = Value(original, Style), labels = Value(original, Labels);
            bool blank = (css == null || Object.Equals(css, "")) &&
                         (labels == null || (labels is Map && ((Map)labels).Count == 0));
            bool ours = Same(css, Value(package, Style)) && Same(labels, Value(package, Labels));
            if (!blank && !ours)
                throw new InvalidDataException("检测到自定义外观或其他版本的汉化。已保留现有设置，请先备份并处理冲突。");
            if ((install && ours) || (!install && blank)) return before;

            string result = SetField(body, Style, install ? package[Style].Text : "\"\"");
            result = SetField(result, Labels, install ? package[Labels].Text : "{}");
            var after = Fields(result);
            foreach (var pair in original) {
                if (pair.Key == Style || pair.Key == Labels) continue;
                Require(after.ContainsKey(pair.Key) && after[pair.Key].Text == pair.Value.Text);
            }
            return Utf8.GetBytes((bom ? "\uFEFF" : "") + result);
        }
    }

    internal static class Patch
    {
        internal const string AppName = "DroneFlamesLauncher.exe";
        internal const string BackupName = "DFZH-Restore-1.1.20";
        const string ExeHash = "fe17adf3f385ea56bc92593bb75e71839a51c8177ad30d729eeec5d880ee1992";
        const string LayerHash = "3814ace1afaf9108841eb0809b6ecd47b96f2822e41355d05e6468cee87560f1";

        class Item
        {
            internal string Name, Original, Chinese;
            internal Item(string file, string original, string chinese)
            {
                Name = file;
                Original = original;
                Chinese = chinese;
            }
        }

        static readonly Item[] Assets = {
            new Item("ui/assets/fonts/Rubik-Variable.ttf",
                "552d7aff7fadf0fba9029a30e4c8fd2fb121589f322a3cbad85d1a5299c63a6d",
                "e14ab3358ba5c328c0378f7716088abaafcf9e9de292575cb5038defc95c40d7"),
            new Item("ui/assets/fonts/RussoOne-Regular.ttf",
                "bc0abcc660bd8b7ad3000ecb2898a27c58a29a50f7ec81652fa12e75148d09df",
                "c97f9378ebac9ec0878eb985cebb6ada348418b0b0526c94ee4d7f7352300b6b"),
            new Item("ui/assets/banners/banners.json",
                "4aec4297555a63cebacf18ed439e7795a65887e483912697a0f6ae9ae5df942d",
                "ebfe82b24b3fa9f85452c34179d43d25c8c0864a8e50674e13ffdca25e1c3f33"),
            new Item("ui/assets/videos/videos.json",
                "c60140e9b41842cae4e687309910550f19bac651e45737ba8af54c84885bb483",
                "b3d41cd7f70102cc7c70090d014339e9ac58260ddf723de40e91ec02791cc9c9")
        };

        internal static string Hash(byte[] data)
        {
            using (var sha = SHA256.Create())
                return BitConverter.ToString(sha.ComputeHash(data)).Replace("-", "").ToLowerInvariant();
        }

        static void CheckPath(string file)
        {
            for (string path = Path.GetFullPath(file); path != null; path = Path.GetDirectoryName(path)) {
                if ((File.Exists(path) || Directory.Exists(path)) &&
                    (File.GetAttributes(path) & FileAttributes.ReparsePoint) != 0)
                    throw new IOException("请使用本机的实际目录，不要使用符号链接或目录联接。");
            }
        }

        static byte[] Read(string path)
        {
            CheckPath(path);
            var f = new FileInfo(path);
            if (!f.Exists || f.Length > 8 * 1024 * 1024)
                throw new InvalidDataException("文件缺失或大小异常，无法处理 " + f.Name);
            return File.ReadAllBytes(path);
        }

        static byte[] Verified(string path, string expected)
        {
            var data = Read(path);
            if (Hash(data) != expected)
                throw new InvalidDataException("文件与适配版本不符，已停止。请核对 " + Path.GetFileName(path));
            return data;
        }

        class Change
        {
            internal string PathName;
            internal byte[] From, To;

            internal Change(string path, byte[] from, byte[] to)
            {
                PathName = path;
                From = from;
                To = to;
            }
        }

        static void Replace(string path, byte[] expected, byte[] content)
        {
            CheckPath(path);
            string temp = Path.Combine(Path.GetDirectoryName(path), ".dfzh-" + Guid.NewGuid().ToString("N") + ".tmp");
            bool created = false;
            try {
                using (var f = new FileStream(temp, FileMode.CreateNew, FileAccess.Write, FileShare.None)) {
                    created = true;
                    f.Write(content, 0, content.Length);
                    f.Flush(true);
                }
                Verified(temp, Hash(content));
                if (expected == null) {
                    File.Move(temp, path);
                } else {
                    Verified(path, Hash(expected));
                    File.Replace(temp, path, null);
                }
                created = false;
            } finally {
                if (created && File.Exists(temp)) File.Delete(temp);
            }
        }

        internal static bool Apply(string exe, string profile, string payload, bool install, Func<bool> busy)
        {
            if (busy()) throw new IOException("请先退出游戏，并从系统托盘完全退出启动器。");
            if (!String.Equals(Path.GetFileName(exe), AppName, StringComparison.OrdinalIgnoreCase))
                throw new InvalidDataException("请选择原版 DroneFlamesLauncher.exe。");
            Verified(exe, ExeHash);
            string root = Path.GetDirectoryName(Path.GetFullPath(exe));
            string cfg = Path.Combine(profile, "config.json");
            string backup = Path.Combine(profile, BackupName);
            if (!File.Exists(cfg))
                throw new IOException("未找到启动器的设置。请先运行一次原启动器，再从托盘完全退出。");

            var layer = Verified(Path.Combine(payload, "appearance.json"), LayerHash);
            var settings = Read(cfg);
            byte[] updated;
            try {
                updated = Appearance.Edit(settings, layer, install);
            } catch (InvalidDataException) {
                throw;
            } catch (Exception) {
                throw new InvalidDataException("无法识别本机的设置格式。请用原启动器确认版本和配置。");
            }

            var changes = new List<Change>();
            var copies = new List<Change>();
            foreach (var asset in Assets) {
                string target = Path.Combine(root, asset.Name);
                string local = Path.Combine(backup, Path.GetFileName(asset.Name));
                string source = Path.Combine(payload, asset.Name);
                byte[] before = Read(target);
                byte[] translated = Verified(source, asset.Chinese);
                string current = Hash(before);
                if (current != asset.Original && current != asset.Chinese)
                    throw new InvalidDataException("发现不同版本或自定义文件，已停止。\r\n" + asset.Name);
                bool original = current == asset.Original;
                CheckPath(local);
                if (install && original) {
                    if (File.Exists(local)) Verified(local, asset.Original);
                    else copies.Add(new Change(local, null, before));
                    changes.Add(new Change(target, before, translated));
                } else if (!install && !original) {
                    if (!File.Exists(local))
                        throw new IOException("未找到该版本原始资源备份。请使用安装时的 Windows 账号，或用原安装包还原界面。");
                    changes.Add(new Change(target, before, Verified(local, asset.Original)));
                }
            }
            if (Hash(settings) != Hash(updated)) changes.Add(new Change(cfg, settings, updated));
            if (changes.Count == 0) return false;

            // All inputs have passed validation. Backup contains only four verified
            // public resources. No login data or full profile is copied there.
            if (copies.Count > 0) {
                CheckPath(backup);
                Directory.CreateDirectory(backup);
                foreach (var copy in copies) Replace(copy.PathName, null, copy.To);
            }
            if (install) {
                foreach (var asset in Assets)
                    Verified(Path.Combine(backup, Path.GetFileName(asset.Name)), asset.Original);
            }

            int written = 0;
            try {
                foreach (var item in changes) {
                    if (busy()) throw new IOException("检测到游戏或启动器运行中，已停止安装。");
                    Replace(item.PathName, item.From, item.To);
                    written++;
                    Verified(item.PathName, Hash(item.To));
                }
            } catch {
                bool restored = true;
                while (written > 0) {
                    var item = changes[--written];
                    try { Replace(item.PathName, item.To, item.From); }
                    catch (Exception) { restored = false; }
                }
                if (!restored) throw new IOException("自动回退未完成。请关闭游戏与启动器，再运行“还原原版”。原始资源备份已保留。");
                throw;
            }
            return true;
        }
    }

    internal sealed class Window : Form
    {
        readonly TextBox target = new TextBox();
        readonly Button install = new Button();
        readonly Button restore = new Button();

        internal Window()
        {
            Text = "DroneFlames · 启动器简中补丁 v2.0.0";
            Font = SystemFonts.MessageBoxFont;
            AutoScaleMode = AutoScaleMode.Dpi;
            AutoScaleDimensions = new SizeF(96, 96);
            ClientSize = new Size(612, 308);
            FormBorderStyle = FormBorderStyle.FixedDialog;
            MaximizeBox = false;
            StartPosition = FormStartPosition.CenterScreen;
            var title = new Label { Left=20, Top=17, Width=572, Height=30,
                Text="选择 Windows 版 DroneFlamesLauncher.exe（1.1.20）",
                Font=new Font(Font.FontFamily, 12, FontStyle.Bold) };
            var help = new Label { Left=20, Top=56, Width=572, Height=47,
                Text="请先运行一次原启动器，再从系统托盘完全退出。安装与还原时也请关闭游戏。\r\n本工具只处理启动器界面。游戏补丁需另外安装。" };
            target.SetBounds(20, 107, 470, 28);
            target.ReadOnly = true;
            var pick = new Button { Left=500, Top=103, Width=92, Height=32, Text="选择文件" };
            pick.Click += delegate {
                using (var d = new OpenFileDialog()) {
                    d.Filter = "DroneFlames Launcher|DroneFlamesLauncher.exe";
                    d.Title = "选择原启动器";
                    d.CheckFileExists = true;
                    d.RestoreDirectory = true;
                    if (d.ShowDialog(this) == DialogResult.OK) {
                        target.Text = d.FileName;
                        install.Enabled = restore.Enabled = true;
                    }
                }
            };
            var note = new Label { Left=20, Top=153, Width=572, Height=66,
                Text="程序会备份原来的两套字体和两份媒体目录，并更新当前用户的两项外观设置。\r\n遇到其他外观定制或不匹配的文件时会停止。不会修改账号或联机设置。\r\n还原需要保留安装时的本机备份。详情见 README.txt。" };
            var author = new Label { Left=20, Top=238, Width=238, Height=52,
                Text="原作 SNAIPIX STUDIO\r\n汉化 YunShan_You（悠云山）" };
            install.Text = "安装简中";
            install.SetBounds(261, 243, 108, 38);
            install.Enabled = false;
            install.Click += delegate { Change(true); };
            restore.Text = "还原原版";
            restore.SetBounds(377, 243, 108, 38);
            restore.Enabled = false;
            restore.Click += delegate { Change(false); };
            var cancel = new Button { Left=493, Top=243, Width=99, Height=38, Text="关闭", DialogResult=DialogResult.Cancel };
            cancel.Click += delegate { Close(); };
            CancelButton = cancel;
            Controls.AddRange(new Control[] { title, help, pick, target, note, author, install, restore, cancel });
        }

        static bool Running()
        {
            foreach (string name in new[] { "DroneFlamesLauncher", "DroneFlames" }) {
                var processes = Process.GetProcessesByName(name);
                foreach (var p in processes) p.Dispose();
                if (processes.Length != 0) return true;
            }
            return false;
        }

        void Change(bool enable)
        {
            string result;
            try {
                string local = Environment.GetFolderPath(Environment.SpecialFolder.LocalApplicationData);
                if (String.IsNullOrEmpty(local)) throw new IOException("无法定位本地设置目录。");
                bool changed = Patch.Apply(target.Text, Path.Combine(local, "DroneFlamesLauncher"),
                    Path.Combine(AppDomain.CurrentDomain.BaseDirectory, "data"), enable, Running);
                if (enable)
                    result = changed ? "已应用简体中文。请使用原来的启动器或快捷方式启动。" : "当前已使用简体中文，无需重复安装。";
                else
                    result = changed ? "已还原原版界面。游戏内语言不受影响。" : "原版界面已就绪，无需重复还原。";
            } catch (UnauthorizedAccessException) {
                result = "无法写入目标目录。请检查文件权限及占用情况。";
            } catch (IOException e) {
                result = e.Message;
            } catch (InvalidDataException e) {
                result = e.Message;
            } catch (Exception) {
                result = "操作未完成。请核对说明中的适配版本、文件完整性与可写权限。";
            }
            MessageBox.Show(this, result, Text, MessageBoxButtons.OK, MessageBoxIcon.Information);
        }

        [STAThread]
        static void Main()
        {
            Application.EnableVisualStyles();
            Application.SetCompatibleTextRenderingDefault(false);
            Application.Run(new Window());
        }
    }
}
