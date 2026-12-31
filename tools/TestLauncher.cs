// Offline integration tests for the compiled community tool. The launcher is
// copied into a new fixture solely to check its hash. It is never executed.
using System;
using System.Collections.Generic;
using System.Drawing;
using System.IO;
using System.Linq;
using System.Reflection;
using System.Text;
using System.Web.Script.Serialization;
using System.Windows.Forms;
using Map = System.Collections.Generic.Dictionary<string, object>;

class TestLauncher
{
    static readonly string[] Paths = {
        "ui/assets/fonts/Rubik-Variable.ttf",
        "ui/assets/fonts/RussoOne-Regular.ttf",
        "ui/assets/videos/videos.json",
        "ui/assets/banners/banners.json"
    };
    static string original, payload, target, exe, cfg, profile;
    static MethodInfo apply;
    static int checks;
    static readonly JavaScriptSerializer Json = new JavaScriptSerializer();
    static readonly UTF8Encoding Utf8 = new UTF8Encoding(false, true);

    static void Check(bool value, string label)
    {
        checks++;
        if (!value) throw new Exception("FAIL " + label);
    }

    static bool Change(bool install, Func<bool> busy = null)
    {
        if (busy == null) busy = delegate { return false; };
        try {
            return (bool)apply.Invoke(null, new object[] { exe, profile, payload, install, busy });
        } catch (TargetInvocationException ex) {
            throw ex.InnerException;
        }
    }

    static void SameAssets(string folder)
    {
        foreach (var file in Paths)
            Check(File.ReadAllBytes(Path.Combine(folder, file)).SequenceEqual(File.ReadAllBytes(Path.Combine(target, file))), file);
    }

    static void Reject(bool enable, string name, Func<bool> busy = null)
    {
        var files = Paths.Select(x => Path.Combine(target, x)).Concat(new[] { exe, cfg }).Where(File.Exists).ToArray();
        var before = files.Select(File.ReadAllBytes).ToList();
        bool rejected = false;
        try { Change(enable, busy); }
        catch (IOException) { rejected = true; }
        catch (InvalidDataException) { rejected = true; }
        Check(rejected, name);
        for (int i=0; i<files.Length; i++) Check(before[i].SequenceEqual(File.ReadAllBytes(files[i])), name + " changed a file");
    }

    [STAThread]
    static int Main(string[] args)
    {
        if (args.Length != 5) {
            Console.Error.WriteLine("Usage: TestLauncher tool.exe data-dir original-launcher.exe original-ui-parent new-temporary-path");
            return 2;
        }
        string root = Path.GetFullPath(args[4]);
        if (Directory.Exists(root) || File.Exists(root)) throw new IOException("Choose a new test directory.");
        string inputExe = Path.GetFullPath(args[2]);
        original = Path.GetFullPath(args[3]);
        payload = Path.GetFullPath(args[1]);
        target = Path.Combine(root, "中文 路径", "Launcher");
        profile = Path.Combine(root, "simulated profile");
        exe = Path.Combine(target, "DroneFlamesLauncher.exe");
        cfg = Path.Combine(profile, "config.json");
        Directory.CreateDirectory(target);
        Directory.CreateDirectory(profile);
        File.Copy(inputExe, exe);
        foreach (var path in Paths) {
            Directory.CreateDirectory(Path.GetDirectoryName(Path.Combine(target, path)));
            File.Copy(Path.Combine(original, path), Path.Combine(target, path));
        }
        // Load only the version of the patch tool the tester has already approved.
        var assembly = Assembly.Load(File.ReadAllBytes(args[0]));
        apply = assembly.GetType("DroneFlamesZH.Patch", true).GetMethod("Apply", BindingFlags.NonPublic | BindingFlags.Static);
        Reject(true, "missing profile");
        Check(!File.Exists(cfg), "no synthetic profile created");
        string unrelated = "\"ui_language\":\"ru\",\"mcp_enabled\":false,\"install_root\":\"D:\\\\Games\","
            + "\"keep\":[null,1.2500,9223372036854775807,{\"escaped\":\"\\\"}[],\\u0041\","
            + "\"mcp_custom_css\":\"nested\"}]";
        string baseCfg = "{\r\n  " + unrelated + ",\r\n  \"mcp_custom_css\" : \"\", \"mcp_element_overrides\": {}\r\n}\r\n";
        byte[] pristine = Utf8.GetBytes("\uFEFF" + baseCfg);
        File.WriteAllBytes(cfg, pristine);
        Reject(true, "already running", delegate { return true; });

        File.AppendAllText(exe, "mismatch");
        Reject(true, "wrong executable");
        File.Copy(inputExe, exe, true);
        var resource = Path.Combine(target, Paths[2]);
        File.AppendAllText(resource, "other");
        Reject(true, "unknown assets");
        File.Copy(Path.Combine(original, Paths[2]), resource, true);
        string style = baseCfg.Replace(" : \"\"", " : \"html{color:blue}\"");
        File.WriteAllText(cfg, style, Utf8);
        Reject(true, "preserve custom style");
        File.WriteAllText(cfg, baseCfg.Replace(": {}", ": {\"#own\":{\"text\":\"自定义\"}}"), Utf8);
        Reject(true, "preserve custom labels");
        File.WriteAllText(cfg, "{bad json", Utf8);
        Reject(true, "malformed config");
        File.WriteAllText(cfg, baseCfg.Replace(" : \"\"", " : \"\", \"mcp_custom_css\":\"\""), Utf8);
        Reject(true, "duplicate key");
        File.WriteAllBytes(cfg, pristine);
        int n = 0;
        Reject(true, "rollback mid-operation", delegate { return ++n == 4; });
        Check(n == 4, "rollback reached third resource");
        SameAssets(original);

        Check(Change(true), "first install");
        SameAssets(payload);
        var applied = File.ReadAllBytes(cfg);
        var text = File.ReadAllText(cfg);
        var map = Json.Deserialize<Map>(text);
        var package = Json.Deserialize<Map>(File.ReadAllText(Path.Combine(payload, "appearance.json")));
        Check(text.Contains(unrelated), "untouched preferences");
        Check(applied.Take(3).SequenceEqual(pristine.Take(3)), "UTF-8 BOM preserved");
        Check((bool)map["mcp_enabled"] == false, "MCP flag");
        foreach (var key in package.Keys)
            Check(Json.Serialize(map[key]) == Json.Serialize(package[key]), "full appearance " + key);
        Check(((Map)map["mcp_element_overrides"]).Count == 340, "label count");
        Check(!Change(true) && applied.SequenceEqual(File.ReadAllBytes(cfg)), "idempotent install");
        string backup = Path.Combine(profile, "DFZH-Restore-1.1.20");
        Check(Directory.GetFiles(backup).Length == 4, "only four assets in backup");
        foreach (var file in Paths)
            Check(File.ReadAllBytes(Path.Combine(backup, Path.GetFileName(file))).SequenceEqual(
                File.ReadAllBytes(Path.Combine(original, file))), "verified backup " + file);

        var backupFile = Path.Combine(backup, Path.GetFileName(Paths[1]));
        File.AppendAllText(backupFile, "changed");
        Reject(false, "damaged backup");
        File.Copy(Path.Combine(original, Paths[1]), backupFile, true);
        File.WriteAllText(cfg, text.Replace("DF-ZH-1.1.20", "custom"), Utf8);
        Reject(false, "preserve new user customization");
        File.WriteAllBytes(cfg, applied);
        Check(Change(false), "uninstall");
        SameAssets(original);
        Check(pristine.SequenceEqual(File.ReadAllBytes(cfg)), "exact profile round-trip");
        Check(!Change(false), "idempotent uninstall");
        File.WriteAllText(cfg, "{" + unrelated + "}", Utf8);
        Check(Change(true) && File.ReadAllText(cfg).Contains(unrelated), "add missing external fields");
        Check(Change(false) && File.ReadAllText(cfg).Contains(unrelated), "restore default values");
        SameAssets(original);
        Check(File.ReadAllBytes(exe).SequenceEqual(File.ReadAllBytes(inputExe)), "exe unchanged");
        Check(!Directory.EnumerateFiles(root, "*.tmp", SearchOption.AllDirectories).Any(), "no temporary files left");

        Console.WriteLine("PASS {0} checks. The original game and launcher were not run.", checks);
        return 0;
    }
}
