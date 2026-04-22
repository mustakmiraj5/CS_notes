# C# Understanding Notes

## 1. `using System` is Unnecessary in .NET 6+

In .NET 6+, the SDK automatically includes **implicit global usings** for common namespaces, so `using System;` is redundant in modern projects.

Auto-included namespaces for console apps include:
- `System`
- `System.IO`
- `System.Collections.Generic`
- `System.Linq`
- `System.Threading.Tasks`

**When you still need explicit `using`:**
- Namespaces NOT in the implicit list (e.g. `System.Text.RegularExpressions`, `System.Net.Http`)
- Projects targeting .NET 5 or below
- If implicit usings are disabled in `.csproj` via `<ImplicitUsings>disable</ImplicitUsings>`

---

## 2. Top-level Statements vs Traditional Style

C# supports two styles for writing executable code. Both generate an entry point (`Main`), so **you cannot mix them in the same file** — doing so causes a compile error (`CS8805`).

---

### Style 1: Top-level Statements (C# 9+ / .NET 5+)
**Also called:** Script-style, Minimal program, Implicit Main

Write code directly at the top of the file — no class or method needed. The compiler secretly wraps it in a `Program.Main` for you.

```csharp
// hello.cs
Console.WriteLine("Hello!");
Console.WriteLine($"Today is {DateTime.Now:dddd}");
```

What the compiler generates behind the scenes:
```csharp
partial class Program {
    static void Main(string[] args) {
        Console.WriteLine("Hello!");
        Console.WriteLine($"Today is {DateTime.Now:dddd}");
    }
}
```

---

### Style 2: Traditional Style (all C# versions)
**Also called:** Explicit Main, Boilerplate style, Class-based / Namespace-based

Manually declare the namespace, class, and `Main` entry point.

```csharp
// hello.cs
namespace MyApp
{
    class Program
    {
        static void Main(string[] args)
        {
            Console.WriteLine("Hello!");
            Console.WriteLine($"Today is {DateTime.Now:dddd}");
        }
    }
}
```

**Key rule:** Only one entry point is allowed per program. Mixing both styles causes a compile error (`CS8805`).

| | Top-level | Traditional |
|---|---|---|
| Boilerplate | None | Namespace + class + Main |
| Best for | Scripts, learning, small programs | Larger apps, explicit control |
| .NET version | .NET 5+ | All versions |
