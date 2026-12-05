using System;
using System.Collections.Generic;
using System.IO;
using System.Text;
using System.Xml;
using CodeWalker.GameFiles;

// CwProbe — headless CodeWalker.Core driver (boss-approved 2026-12-04).
// Commands:
//   probe <file.ydd|yft|ytd|ymt>          -> one JSON object describing the file
//   ymtxml <file.ymt> <out.xml>           -> dump binary ymt as CodeWalker XML
//   ymtbuild <in.ymt.xml> <out.ymt>       -> build binary ymt from CodeWalker XML
//   batch <dir> <out.jsonl>               -> probe every GTA file under dir, JSONL out
class Program
{
    static string J(string s)
    {
        if (s == null) return "null";
        var sb = new StringBuilder();
        sb.Append('"');
        foreach (var c in s)
        {
            switch (c)
            {
                case '"': sb.Append("\\\""); break;
                case '\\': sb.Append("\\\\"); break;
                case '\n': sb.Append("\\n"); break;
                case '\r': sb.Append("\\r"); break;
                case '\t': sb.Append("\\t"); break;
                default:
                    if (c < 32) sb.Append("\\u").Append(((int)c).ToString("x4"));
                    else sb.Append(c);
                    break;
            }
        }
        sb.Append('"');
        return sb.ToString();
    }

    static int Main(string[] args)
    {
        if (args.Length < 1) { Console.Error.WriteLine("usage: probe|ymtxml|ymtbuild|batch ..."); return 2; }
        try
        {
            switch (args[0])
            {
                case "probe":
                    Console.WriteLine(Probe(args[1]));
                    return 0;
                case "ymtxml":
                    {
                        var data = File.ReadAllBytes(args[1]);
                        var ymt = new YmtFile();
                        ymt.Load(data);
                        string fn;
                        var xml = MetaXml.GetXml(ymt, out fn);
                        File.WriteAllText(args[2], xml);
                        Console.WriteLine("wrote " + args[2] + " (" + xml.Length + " chars)");
                        return 0;
                    }
                case "ymtbuild":
                    {
                        var doc = new XmlDocument();
                        doc.Load(args[1]);
                        var bytes = XmlMeta.GetRSCData(doc);
                        if (bytes == null) { Console.Error.WriteLine("GetPSOData returned null"); return 1; }
                        File.WriteAllBytes(args[2], bytes);
                        Console.WriteLine("wrote " + args[2] + " (" + bytes.Length + " bytes)");
                        return 0;
                    }
                case "rpfextract":
                    {
                        var rpfPath = args[1];
                        var outDir = args[2];
                        Directory.CreateDirectory(outDir);
                        var rpf = new RpfFile(rpfPath, Path.GetFileName(rpfPath));
                        rpf.ScanStructure(s2 => { }, s2 => Console.Error.WriteLine("rpf: " + s2));
                        if (rpf.LastException != null) { Console.Error.WriteLine("RPF load failed: " + rpf.LastException.Message); return 1; }
                        var filter = args.Length > 3 ? args[3] : "";
                        int n = 0;
                        foreach (var e in rpf.AllEntries)
                        {
                            var fe = e as RpfFileEntry;
                            if (fe == null) continue;
                            if (filter.Length > 0 && (fe.Name ?? "").IndexOf(filter, StringComparison.OrdinalIgnoreCase) < 0) continue;
                            var ext = Path.GetExtension(fe.NameLower ?? fe.Name ?? "").ToLowerInvariant();
                            if (ext != ".ydd" && ext != ".yft" && ext != ".ytd" && ext != ".ymt" && ext != ".ydr" && ext != ".rpf") continue;
                            try
                            {
                                var bytes = rpf.ExtractFile(fe);
                                if (bytes == null) continue;
                                var rel = (fe.Path ?? fe.Name).Replace('\\', '/').TrimStart('/');
                                var dest = Path.Combine(outDir, rel);
                                Directory.CreateDirectory(Path.GetDirectoryName(dest));
                                File.WriteAllBytes(dest, bytes);
                                n++;
                            }
                            catch (Exception ex) { Console.Error.WriteLine("extract fail " + fe.Name + ": " + ex.Message); }
                        }
                        Console.WriteLine("extracted " + n + " files from " + rpfPath);
                        return 0;
                    }
                case "rpfprobe":
                    {
                        var outRows = new List<string>();
                        WalkRpf(args[1], "", outRows);
                        File.WriteAllLines(args[2], outRows);
                        Console.WriteLine("rpfprobed " + outRows.Count + " entries -> " + args[2]);
                        return 0;
                    }
                case "batch":
                    {
                        var dir = args[1];
                        var outPath = args[2];
                        var files = new List<string>();
                        foreach (var f in Directory.GetFiles(dir, "*.*", SearchOption.AllDirectories))
                        {
                            var e = Path.GetExtension(f).ToLowerInvariant();
                            if (e == ".ydd" || e == ".yft" || e == ".ytd" || e == ".ymt" || e == ".ydr")
                                files.Add(f);
                        }
                        files.Sort();
                        using (var w = new StreamWriter(outPath))
                        {
                            foreach (var f in files)
                            {
                                string line;
                                try { line = Probe(f); }
                                catch (Exception ex) { line = "{\"file\":" + J(f) + ",\"ok\":false,\"error\":" + J(ex.GetType().Name + ": " + ex.Message) + "}"; }
                                w.WriteLine(line);
                            }
                        }
                        Console.WriteLine("probed " + files.Count + " files -> " + outPath);
                        return 0;
                    }
            }
        }
        catch (Exception ex)
        {
            Console.Error.WriteLine("FAIL: " + ex);
            return 1;
        }
        return 2;
    }

    static string Probe(string path)
    {
        var ext = Path.GetExtension(path).ToLowerInvariant();
        var data = File.ReadAllBytes(path);
        var sb = new StringBuilder();
        sb.Append("{\"file\":").Append(J(path));
        sb.Append(",\"bytes\":").Append(data.Length);
        sb.Append(",\"type\":").Append(J(ext.TrimStart('.')));
        switch (ext)
        {
            case ".yft":
                {
                    var yft = new YftFile();
                    yft.Load(data);
                    var frag = yft.Fragment;
                    sb.Append(",\"ok\":true");
                    sb.Append(",\"fragName\":").Append(J(frag?.Name));
                    var dr = frag?.Drawable;
                    sb.Append(",\"drawableName\":").Append(J(dr?.Name));
                    var skel = dr?.Skeleton;
                    AppendSkeleton(sb, skel);
                    break;
                }
            case ".ydd":
            case ".ydr":
                {
                    Drawable[] drawables = null;
                    Skeleton skel = null;
                    if (ext == ".ydd")
                    {
                        var ydd = new YddFile();
                        ydd.Load(data);
                        drawables = ydd.Drawables;
                    }
                    else
                    {
                        var ydr = new YdrFile();
                        ydr.Load(data);
                        drawables = new[] { ydr.Drawable };
                        skel = ydr.Drawable?.Skeleton;
                    }
                    sb.Append(",\"ok\":true");
                    sb.Append(",\"drawables\":[");
                    if (drawables != null)
                    {
                        bool first = true;
                        foreach (var d in drawables)
                        {
                            if (d == null) continue;
                            if (!first) sb.Append(",");
                            first = false;
                            AppendDrawable(sb, d);
                        }
                    }
                    sb.Append("]");
                    if (skel != null) AppendSkeleton(sb, skel);
                    break;
                }
            case ".ytd":
                {
                    var ytd = new YtdFile();
                    ytd.Load(data);
                    sb.Append(",\"ok\":true");
                    sb.Append(",\"textures\":[");
                    var td = ytd.TextureDict;
                    if (td?.Textures?.data_items != null)
                    {
                        bool first = true;
                        foreach (var t in td.Textures.data_items)
                        {
                            if (t == null) continue;
                            if (!first) sb.Append(",");
                            first = false;
                            sb.Append("{\"name\":").Append(J(t.Name));
                            sb.Append(",\"w\":").Append(t.Width);
                            sb.Append(",\"h\":").Append(t.Height);
                            sb.Append(",\"format\":").Append(J(t.Format.ToString()));
                            sb.Append("}");
                        }
                    }
                    sb.Append("]");
                    break;
                }
            case ".ymt":
                {
                    var ymt = new YmtFile();
                    ymt.Load(data);
                    sb.Append(",\"ok\":true");
                    string fn;
                    var xml = MetaXml.GetXml(ymt, out fn);
                    // root element name of the meta = first element tag in the xml body
                    string root = null;
                    var xd = new XmlDocument();
                    xd.LoadXml(xml);
                    root = xd.DocumentElement?.Name;
                    sb.Append(",\"metaRoot\":").Append(J(root));
                    sb.Append(",\"xmlChars\":").Append(xml.Length);
                    break;
                }
            default:
                sb.Append(",\"ok\":false,\"error\":\"unsupported ext\"");
                break;
        }
        sb.Append("}");
        return sb.ToString();
    }


    static void WalkRpf(string rpfPath, string prefix, List<string> rows)
    {
        var rpf = new RpfFile(rpfPath, Path.GetFileName(rpfPath));
        rpf.ScanStructure(x => { }, x => { });
        if (rpf.LastException != null) { Console.Error.WriteLine("rpf scan fail " + rpfPath + ": " + rpf.LastException.Message); return; }
        WalkRpfObj(rpf, prefix + Path.GetFileName(rpfPath), rows);
    }

    static void WalkRpfObj(RpfFile rpf, string prefix, List<string> rows)
    {
        if (rpf.AllEntries != null)
        {
            foreach (var e in rpf.AllEntries)
            {
                var fe = e as RpfFileEntry;
                if (fe == null) continue;
                var ext = Path.GetExtension(fe.NameLower ?? fe.Name ?? "").ToLowerInvariant();
                if (ext != ".ydd" && ext != ".yft" && ext != ".ytd" && ext != ".ymt" && ext != ".ydr") continue;
                var virtPath = prefix + "::" + (fe.Path ?? fe.Name);
                try
                {
                    var data = rpf.ExtractFile(fe);
                    if (data == null) { rows.Add("{\"file\":" + J(virtPath) + ",\"ok\":false,\"error\":\"ExtractFile returned null\"}"); continue; }
                    rows.Add(ProbeEntry(ext, virtPath, data, fe));
                }
                catch (Exception ex)
                {
                    rows.Add("{\"file\":" + J(virtPath) + ",\"ok\":false,\"error\":" + J(ex.GetType().Name + ": " + ex.Message) + "}");
                }
            }
        }
        if (rpf.Children != null)
        {
            foreach (var child in rpf.Children)
            {
                WalkRpfObj(child, prefix + "::" + child.Name, rows);
            }
        }
    }

    static string ProbeEntry(string ext, string virtPath, byte[] data, RpfFileEntry entry)
    {
        var sb = new StringBuilder();
        sb.Append("{\"file\":").Append(J(virtPath));
        sb.Append(",\"bytes\":").Append(data.Length);
        sb.Append(",\"type\":").Append(J(ext.TrimStart('.')));
        switch (ext)
        {
            case ".yft":
                {
                    var yft = new YftFile();
                    yft.Load(data, entry);
                    var frag = yft.Fragment;
                    sb.Append(",\"ok\":true");
                    sb.Append(",\"fragName\":").Append(J(frag != null ? frag.Name : null));
                    var dr = frag != null ? frag.Drawable : null;
                    sb.Append(",\"drawableName\":").Append(J(dr != null ? dr.Name : null));
                    AppendSkeleton(sb, dr != null ? dr.Skeleton : null);
                    break;
                }
            case ".ydd":
            case ".ydr":
                {
                    Drawable[] drawables = null;
                    Skeleton skel = null;
                    if (ext == ".ydd")
                    {
                        var ydd = new YddFile();
                        ydd.Load(data, entry);
                        drawables = ydd.Drawables;
                    }
                    else
                    {
                        var ydr = new YdrFile();
                        ydr.Load(data, entry);
                        drawables = new[] { ydr.Drawable };
                        skel = ydr.Drawable != null ? ydr.Drawable.Skeleton : null;
                    }
                    sb.Append(",\"ok\":true");
                    sb.Append(",\"drawables\":[");
                    if (drawables != null)
                    {
                        bool first = true;
                        foreach (var d in drawables)
                        {
                            if (d == null) continue;
                            if (!first) sb.Append(",");
                            first = false;
                            AppendDrawable(sb, d);
                        }
                    }
                    sb.Append("]");
                    if (skel != null) AppendSkeleton(sb, skel);
                    break;
                }
            case ".ytd":
                {
                    var ytd = new YtdFile();
                    ytd.Load(data, entry);
                    sb.Append(",\"ok\":true");
                    sb.Append(",\"textures\":[");
                    var td = ytd.TextureDict;
                    if (td != null && td.Textures != null && td.Textures.data_items != null)
                    {
                        bool first = true;
                        foreach (var t in td.Textures.data_items)
                        {
                            if (t == null) continue;
                            if (!first) sb.Append(",");
                            first = false;
                            sb.Append("{\"name\":").Append(J(t.Name));
                            sb.Append(",\"w\":").Append(t.Width);
                            sb.Append(",\"h\":").Append(t.Height);
                            sb.Append(",\"format\":").Append(J(t.Format.ToString()));
                            sb.Append("}");
                        }
                    }
                    sb.Append("]");
                    break;
                }
            case ".ymt":
                {
                    var ymt = new YmtFile();
                    ymt.Load(data, entry);
                    sb.Append(",\"ok\":true");
                    string fn;
                    var xml = MetaXml.GetXml(ymt, out fn);
                    var xd = new XmlDocument();
                    xd.LoadXml(xml);
                    sb.Append(",\"metaRoot\":").Append(J(xd.DocumentElement != null ? xd.DocumentElement.Name : null));
                    sb.Append(",\"xmlChars\":").Append(xml.Length);
                    break;
                }
            default:
                sb.Append(",\"ok\":false,\"error\":\"unsupported ext\"");
                break;
        }
        sb.Append("}");
        return sb.ToString();
    }

    static void AppendSkeleton(StringBuilder sb, Skeleton skel)
    {
        sb.Append(",\"skeleton\":");
        if (skel == null) { sb.Append("null"); return; }
        sb.Append("{\"boneCount\":").Append(skel.BonesCount);
        sb.Append(",\"bones\":[");
        var bones = skel.Bones?.Items;
        if (bones != null)
        {
            bool first = true;
            foreach (var b in bones)
            {
                if (b == null) continue;
                if (!first) sb.Append(",");
                first = false;
                sb.Append("{\"i\":").Append(b.Index);
                sb.Append(",\"name\":").Append(J(b.Name));
                sb.Append(",\"parent\":").Append(b.ParentIndex);
                sb.Append(",\"tag\":").Append(b.Tag);
                sb.Append("}");
            }
        }
        sb.Append("]}");
    }

    static void AppendDrawable(StringBuilder sb, Drawable d)
    {
        sb.Append("{\"name\":").Append(J(d.Name));
        long verts = 0; int geoms = 0; int models = 0;
        var allModels = new List<DrawableModel[]>
        {
            d.DrawableModels?.High, d.DrawableModels?.Med, d.DrawableModels?.Low, d.DrawableModels?.VLow
        };
        foreach (var arr in allModels)
        {
            if (arr == null) continue;
            foreach (var m in arr)
            {
                if (m == null) continue;
                models++;
                if (m.Geometries != null)
                    foreach (var g in m.Geometries)
                    {
                        if (g == null) continue;
                        geoms++;
                        if (g.VertexBuffer != null) verts += g.VertexBuffer.VertexCount;
                    }
            }
        }
        sb.Append(",\"models\":").Append(models);
        sb.Append(",\"geometries\":").Append(geoms);
        sb.Append(",\"vertices\":").Append(verts);
        sb.Append(",\"skinned\":").Append(d.Skeleton != null ? "true" : "false");
        sb.Append(",\"boneCount\":").Append(d.Skeleton != null ? d.Skeleton.BonesCount : 0);
        // embedded textures via shader group
        sb.Append(",\"textures\":[");
        var sg = d.ShaderGroup;
        var td = sg?.TextureDictionary;
        if (td?.Textures?.data_items != null)
        {
            bool first = true;
            foreach (var t in td.Textures.data_items)
            {
                if (t == null) continue;
                if (!first) sb.Append(",");
                first = false;
                sb.Append(J(t.Name));
            }
        }
        sb.Append("]");
        sb.Append(",\"shaderCount\":").Append(sg?.Shaders?.data_items?.Length ?? 0);
        sb.Append("}");
    }
}
