# C# Interview Preparation Notes
### For ASP.NET Backend Developers

> **How to use this:** Each topic has a concept explanation, code examples, common interview questions, and gotchas. Read actively — type out the examples, don't just skim them.

---

## Table of Contents

1. [Variables, Data Types & Type System](#1-variables-data-types--type-system)
2. [Operators & Control Flow](#2-operators--control-flow)
3. [Strings](#3-strings)
4. [Object-Oriented Programming](#4-object-oriented-programming)
5. [Collections & Generics](#5-collections--generics)
6. [LINQ](#6-linq)
7. [Delegates, Events & Lambda Expressions](#7-delegates-events--lambda-expressions)
8. [Exception Handling](#8-exception-handling)
9. [Asynchronous Programming](#9-asynchronous-programming)
10. [Dependency Injection](#10-dependency-injection)
11. [Records, Structs & Modern C# Features](#11-records-structs--modern-c-features)
12. [JSON Serialization & File I/O](#12-json-serialization--file-io)
13. [Attributes & Reflection](#13-attributes--reflection)
14. [Namespaces & Project Structure](#14-namespaces--project-structure)

---

## 1. Variables, Data Types & Type System

### Value Types vs Reference Types

This is one of the most fundamental concepts in C# and a very common interview topic.

**Value types** are stored on the **stack**. When you assign a value type to another variable, a **copy** is made.

**Reference types** are stored on the **heap**. When you assign a reference type, both variables point to the **same object**.

```csharp
// ---- VALUE TYPES ----
int a = 10;
int b = a;   // b is a COPY of a
b = 99;
Console.WriteLine(a); // 10 — a is unchanged

// ---- REFERENCE TYPES ----
var list1 = new List<int> { 1, 2, 3 };
var list2 = list1;   // list2 points to the SAME list
list2.Add(4);
Console.WriteLine(list1.Count); // 4 — list1 is affected!
```

**Common value types:** `int`, `double`, `float`, `decimal`, `bool`, `char`, `struct`, `enum`

**Common reference types:** `string`, `class`, `array`, `interface`, `delegate`

> ⚠️ **Gotcha:** `string` is a reference type but behaves like a value type because it is **immutable**. Every modification creates a new string object.

```csharp
string s1 = "hello";
string s2 = s1;
s2 = "world";
Console.WriteLine(s1); // "hello" — s1 is unchanged
```

---

### Nullable Types

By default, value types cannot be `null`. Nullable types allow this.

```csharp
int age = null;        // ❌ Compile error
int? age = null;       // ✅ Nullable int

// Check before using
if (age.HasValue)
{
    Console.WriteLine(age.Value);
}

// Shorthand with null-coalescing
int displayAge = age ?? 0; // Use 0 if age is null

// Null-conditional operator
string name = null;
int? length = name?.Length; // null, not an exception
```

---

### Type Casting

```csharp
// Implicit cast — safe, no data loss
int num = 100;
double d = num; // int → double is always safe

// Explicit cast — may lose data
double price = 9.99;
int rounded = (int)price; // 9 — truncates decimal

// Safe casting with 'as' — returns null if cast fails (reference types only)
object obj = "hello";
string str = obj as string; // "hello"
object num2 = 42;
string fail = num2 as string; // null — no exception

// Type check with 'is'
if (obj is string s)
{
    Console.WriteLine(s.ToUpper()); // Pattern matching — s is already cast
}
```

---

### `var` Keyword

`var` is compile-time type inference, not dynamic typing. The type is fixed once assigned.

```csharp
var name = "Miraj";      // string — fixed at compile time
var count = 42;           // int
var users = new List<User>(); // List<User>

// var name = "Miraj";
// name = 100; ❌ Compile error — type is already string
```

---

### Interview Questions — Data Types

**Q: What is the difference between `int` and `Int32`?**
A: They are identical. `int` is a C# keyword alias for `System.Int32`. Same size, same behavior.

**Q: What is boxing and unboxing?**
```csharp
// Boxing — value type → object (heap allocation)
int num = 42;
object boxed = num; // boxing — creates a new object on heap

// Unboxing — object → value type (explicit cast required)
int unboxed = (int)boxed;
```
Boxing is expensive because it allocates memory on the heap. Avoid it in performance-critical code (use generics instead).

**Q: What is the difference between `decimal`, `float`, and `double`?**

| Type | Size | Precision | Use For |
|------|------|-----------|---------|
| `float` | 32-bit | ~7 digits | Graphics, sensors |
| `double` | 64-bit | ~15 digits | General math |
| `decimal` | 128-bit | 28-29 digits | **Money, finance** |

```csharp
double d = 0.1 + 0.2;
Console.WriteLine(d);          // 0.30000000000000004 — floating point error!

decimal m = 0.1m + 0.2m;
Console.WriteLine(m);          // 0.3 — exact
```

---

## 2. Operators & Control Flow

### Null-Coalescing Operators

These are used constantly in ASP.NET code.

```csharp
string name = null;

// ?? — return right side if left is null
string display = name ?? "Anonymous";    // "Anonymous"

// ??= — assign only if left is null
name ??= "Default";
Console.WriteLine(name);                 // "Default"

// ?. — null-conditional: short-circuit if null
User user = null;
string email = user?.Email;             // null — no NullReferenceException
int? len = user?.Email?.Length;         // null — chaining works too
```

---

### Switch Expressions (C# 8+)

Modern C# replaces verbose `switch` statements with expressions.

```csharp
// Old switch statement
string GetRole(int roleId)
{
    switch (roleId)
    {
        case 1: return "Admin";
        case 2: return "Manager";
        default: return "User";
    }
}

// Modern switch expression — cleaner
string GetRole(int roleId) => roleId switch
{
    1 => "Admin",
    2 => "Manager",
    _ => "User"       // _ is the default case
};

// With pattern matching
string Classify(object obj) => obj switch
{
    int n when n > 0  => "Positive integer",
    int n when n < 0  => "Negative integer",
    string s          => $"String of length {s.Length}",
    null              => "Null value",
    _                 => "Unknown type"
};
```

---

### Ternary Operator

```csharp
int age = 20;
string status = age >= 18 ? "Adult" : "Minor";

// Nested ternary (use sparingly — hurts readability)
string grade = score >= 90 ? "A" : score >= 80 ? "B" : score >= 70 ? "C" : "F";
```

---

### Interview Questions — Control Flow

**Q: What is the difference between `break`, `continue`, and `return` in a loop?**

```csharp
for (int i = 0; i < 10; i++)
{
    if (i == 3) continue; // Skip this iteration, keep looping
    if (i == 7) break;    // Exit the loop entirely
    Console.Write(i + " ");
}
// Output: 0 1 2 4 5 6

// return exits the entire method
```

**Q: What does `??=` do?**
A: It's the null-coalescing assignment. `x ??= y` means "assign y to x only if x is currently null." Equivalent to `if (x == null) x = y`.

---

## 3. Strings

### String Immutability

Every string operation creates a **new string**. The original is never modified.

```csharp
string s = "hello";
string upper = s.ToUpper(); // Creates a NEW string "HELLO"
Console.WriteLine(s);       // "hello" — original unchanged
Console.WriteLine(upper);   // "HELLO"
```

---

### String Interpolation & Formatting

```csharp
string name = "Miraj";
int age = 25;

// String interpolation (preferred)
string msg = $"My name is {name} and I am {age} years old.";

// Format expressions inline
decimal price = 9.99m;
string formatted = $"Price: {price:C}";   // Price: $9.99
string padded = $"{age:D5}";              // 00025
string percent = $"{0.75:P}";            // 75.00%

// Verbatim strings — @ ignores escape sequences
string path = @"C:\Users\Miraj\Documents"; // No need for \\
string multiLine = @"Line 1
Line 2
Line 3";
```

---

### Common String Methods

```csharp
string s = "  Hello, World!  ";

s.Trim()                    // "Hello, World!" — removes whitespace
s.ToUpper()                 // "  HELLO, WORLD!  "
s.ToLower()                 // "  hello, world!  "
s.Contains("World")         // true
s.StartsWith("  Hello")     // true
s.Replace("World", "C#")    // "  Hello, C#!  "
s.Split(',')                // ["  Hello", " World!  "]
s.Substring(7, 5)           // "World" (start index, length)
s.IndexOf("World")          // 9
string.IsNullOrEmpty(s)     // false
string.IsNullOrWhiteSpace(s)// false

// Joining strings
string[] words = { "Hello", "World", "C#" };
string joined = string.Join(", ", words); // "Hello, World, C#"
```

---

### StringBuilder — For Performance

Use `StringBuilder` when building strings in a loop. Concatenating strings with `+` in a loop is O(n²).

```csharp
// ❌ Bad — creates many intermediate string objects
string result = "";
for (int i = 0; i < 1000; i++)
{
    result += i.ToString(); // 1000 allocations!
}

// ✅ Good — single mutable buffer
var sb = new StringBuilder();
for (int i = 0; i < 1000; i++)
{
    sb.Append(i);
}
string result = sb.ToString(); // One final allocation
```

---

### Interview Questions — Strings

**Q: What is the difference between `==` and `.Equals()` for strings?**

```csharp
string a = "hello";
string b = "hello";

Console.WriteLine(a == b);        // true — compares content
Console.WriteLine(a.Equals(b));   // true — compares content

// With object references
object x = new string("hello".ToCharArray());
object y = new string("hello".ToCharArray());

Console.WriteLine(x == y);        // false — compares reference!
Console.WriteLine(x.Equals(y));   // true — string overrides Equals for content
```

**Q: What is string interning?**
A: C# automatically interns string literals — identical string literals share the same memory location. This is why `"hello" == "hello"` is always true even with `==` (reference equality).

---

## 4. Object-Oriented Programming

### Classes & Objects

```csharp
public class BankAccount
{
    // Fields (private by convention)
    private decimal _balance;
    private readonly string _accountNumber; // readonly — set in constructor only

    // Auto-properties
    public string OwnerName { get; set; }
    public DateTime CreatedAt { get; private set; } // Only class can set

    // Computed property
    public bool IsOverdrawn => _balance < 0;

    // Constructor
    public BankAccount(string accountNumber, string ownerName, decimal initialBalance = 0)
    {
        _accountNumber = accountNumber;
        OwnerName = ownerName;
        _balance = initialBalance;
        CreatedAt = DateTime.UtcNow;
    }

    // Methods
    public void Deposit(decimal amount)
    {
        if (amount <= 0) throw new ArgumentException("Amount must be positive.");
        _balance += amount;
    }

    public bool Withdraw(decimal amount)
    {
        if (amount > _balance) return false;
        _balance -= amount;
        return true;
    }

    public decimal GetBalance() => _balance;

    // Override ToString for meaningful output
    public override string ToString() =>
        $"Account {_accountNumber} | Owner: {OwnerName} | Balance: {_balance:C}";
}

// Usage
var account = new BankAccount("ACC001", "Miraj", 1000m);
account.Deposit(500m);
bool success = account.Withdraw(200m);
Console.WriteLine(account); // Account ACC001 | Owner: Miraj | Balance: $1,300.00
```

---

### Interfaces

Interfaces define a **contract** — what a class must do, not how.

```csharp
// Define the contract
public interface INotificationService
{
    Task SendAsync(string recipient, string subject, string message);
    bool IsConfigured { get; }
}

// Email implementation
public class EmailNotificationService : INotificationService
{
    private readonly string _smtpServer;

    public bool IsConfigured => !string.IsNullOrEmpty(_smtpServer);

    public EmailNotificationService(string smtpServer)
    {
        _smtpServer = smtpServer;
    }

    public async Task SendAsync(string recipient, string subject, string message)
    {
        // Send email logic...
        Console.WriteLine($"Email sent to {recipient}: {subject}");
        await Task.CompletedTask;
    }
}

// SMS implementation — same contract, different behavior
public class SmsNotificationService : INotificationService
{
    public bool IsConfigured => true;

    public async Task SendAsync(string recipient, string subject, string message)
    {
        Console.WriteLine($"SMS sent to {recipient}: {message}");
        await Task.CompletedTask;
    }
}

// Consumer depends on the interface, not the implementation
public class UserRegistrationService
{
    private readonly INotificationService _notificationService;

    // ✅ Inject interface — can swap Email/SMS without changing this class
    public UserRegistrationService(INotificationService notificationService)
    {
        _notificationService = notificationService;
    }

    public async Task RegisterAsync(string email)
    {
        // ... register user ...
        await _notificationService.SendAsync(email, "Welcome!", "Thanks for registering.");
    }
}
```

---

### Inheritance

```csharp
// Base class
public abstract class Animal
{
    public string Name { get; }
    public int Age { get; }

    protected Animal(string name, int age) // protected — accessible by derived classes
    {
        Name = name;
        Age = age;
    }

    // virtual — can be overridden
    public virtual string Speak() => "...";

    // abstract — MUST be overridden
    public abstract string GetAnimalType();

    public override string ToString() => $"{GetAnimalType()}: {Name}, Age {Age}";
}

public class Dog : Animal
{
    public string Breed { get; }

    public Dog(string name, int age, string breed) : base(name, age)
    {
        Breed = breed;
    }

    public override string Speak() => "Woof!";
    public override string GetAnimalType() => "Dog";
}

public class Cat : Animal
{
    public Cat(string name, int age) : base(name, age) { }

    public override string Speak() => "Meow!";
    public override string GetAnimalType() => "Cat";
}

// Polymorphism in action
var animals = new List<Animal> { new Dog("Rex", 3, "German Shepherd"), new Cat("Luna", 2) };
foreach (var animal in animals)
{
    Console.WriteLine($"{animal.Name} says: {animal.Speak()}"); // Calls correct override
}
```

---

### Abstract Class vs Interface

This is a **very common interview question**.

| Feature | Abstract Class | Interface |
|---------|---------------|-----------|
| Can have implementation | ✅ Yes | ✅ Yes (default methods, C# 8+) |
| Can have fields | ✅ Yes | ❌ No |
| Constructor | ✅ Yes | ❌ No |
| Multiple inheritance | ❌ No (one base class) | ✅ Yes (many interfaces) |
| Access modifiers | ✅ Yes | Public only |
| Use when | Shared base behavior | Define a contract |

```csharp
// Abstract class — shared behavior + contract
public abstract class BaseRepository<T>
{
    protected readonly DbContext _context; // shared field

    protected BaseRepository(DbContext context) // shared constructor
    {
        _context = context;
    }

    public abstract Task<T?> GetByIdAsync(int id); // must implement
    public abstract Task<IEnumerable<T>> GetAllAsync(); // must implement

    // Shared implementation — all repositories get this for free
    public async Task SaveChangesAsync() => await _context.SaveChangesAsync();
}

// Interface — just a contract
public interface ISoftDeletable
{
    bool IsDeleted { get; set; }
    DateTime? DeletedAt { get; set; }
    void SoftDelete();
}
```

---

### Encapsulation & Access Modifiers

```csharp
public class Order
{
    public int Id { get; private set; }           // Anyone reads, only Order sets
    internal string InternalNote { get; set; }    // Only within same assembly
    protected decimal BasePrice { get; set; }     // Order and subclasses
    private List<OrderItem> _items = new();       // Only Order

    public IReadOnlyList<OrderItem> Items => _items.AsReadOnly(); // expose as read-only

    public void AddItem(OrderItem item)
    {
        if (item == null) throw new ArgumentNullException(nameof(item));
        _items.Add(item);
    }
}
```

---

### Interview Questions — OOP

**Q: What is the difference between `override` and `new` in method hiding?**

```csharp
public class Base
{
    public virtual void Print() => Console.WriteLine("Base");
}

public class Derived : Base
{
    public override void Print() => Console.WriteLine("Derived - override");
}

public class Derived2 : Base
{
    public new void Print() => Console.WriteLine("Derived2 - new (hiding)");
}

Base b1 = new Derived();
b1.Print(); // "Derived - override" — polymorphism works

Base b2 = new Derived2();
b2.Print(); // "Base" — 'new' hides but doesn't override; Base reference calls Base method
```

**Q: Can an interface implement another interface?**
A: Yes. An interface can extend another interface. A class implementing the child interface must implement all methods from both.

```csharp
public interface IReadRepository<T> { Task<T?> GetByIdAsync(int id); }
public interface IWriteRepository<T> { Task AddAsync(T entity); Task DeleteAsync(int id); }
public interface IRepository<T> : IReadRepository<T>, IWriteRepository<T> { } // extends both
```

**Q: What is the `sealed` keyword?**
```csharp
public sealed class PaymentProcessor { } // Cannot be inherited

public class Base
{
    public virtual void Process() { }
}
public class Middle : Base
{
    public sealed override void Process() { } // Cannot be overridden further
}
```

---

## 5. Collections & Generics

### Core Collections Comparison

```csharp
// List<T> — ordered, allows duplicates, O(1) access by index
var list = new List<string> { "apple", "banana", "cherry" };
list.Add("date");
list.Remove("banana");
list.Insert(1, "blueberry"); // Insert at index
string first = list[0];      // O(1) access

// Dictionary<TKey, TValue> — key-value, O(1) lookup
var scores = new Dictionary<string, int>
{
    ["Alice"] = 95,
    ["Bob"] = 87
};
scores["Charlie"] = 91;
bool found = scores.TryGetValue("Alice", out int aliceScore); // Safe get

// HashSet<T> — unique elements, O(1) lookup
var tags = new HashSet<string> { "csharp", "dotnet", "backend" };
tags.Add("csharp"); // Ignored — already exists
bool hasDotnet = tags.Contains("dotnet"); // true

// Queue<T> — FIFO (first in, first out)
var queue = new Queue<string>();
queue.Enqueue("first");
queue.Enqueue("second");
string next = queue.Dequeue(); // "first"

// Stack<T> — LIFO (last in, first out)
var stack = new Stack<int>();
stack.Push(1);
stack.Push(2);
int top = stack.Pop(); // 2
```

---

### Generics

Generics let you write type-safe code that works with any type, avoiding boxing.

```csharp
// Generic class — API response wrapper used in every ASP.NET project
public class ApiResponse<T>
{
    public T? Data { get; set; }
    public string Message { get; set; } = string.Empty;
    public bool Success { get; set; }
    public List<string> Errors { get; set; } = new();

    public static ApiResponse<T> Ok(T data, string message = "Success") =>
        new() { Data = data, Success = true, Message = message };

    public static ApiResponse<T> Fail(string message, List<string>? errors = null) =>
        new() { Success = false, Message = message, Errors = errors ?? new() };
}

// Generic method
public static T? FindFirst<T>(List<T> items, Func<T, bool> predicate)
{
    foreach (var item in items)
        if (predicate(item)) return item;
    return default;
}

// Generic constraints
public class Repository<T> where T : class, IEntity, new()
{
    // T must be: a reference type, implement IEntity, have a parameterless constructor
    public T CreateNew() => new T();
}
```

---

### IEnumerable vs ICollection vs IList vs List

```
IEnumerable<T>       — can iterate (foreach), read-only, deferred execution
    ↓ adds Count, Add, Remove
ICollection<T>       — enumerable + count + add/remove
    ↓ adds indexer, IndexOf, Insert
IList<T>             — collection + index access
    ↓ concrete implementation
List<T>              — full-featured list with extra methods (Sort, Find, etc.)
```

```csharp
// Use the most general type in method signatures
// ✅ Accept IEnumerable — works with List, Array, HashSet, etc.
public decimal CalculateTotal(IEnumerable<OrderItem> items) =>
    items.Sum(i => i.Price * i.Quantity);

// ❌ Don't restrict unnecessarily
public decimal CalculateTotal(List<OrderItem> items) { } // Won't accept arrays
```

---

### Interview Questions — Collections

**Q: What is the difference between `Array` and `List<T>`?**

| Feature | Array | List<T> |
|---------|-------|---------|
| Size | Fixed | Dynamic |
| Performance | Slightly faster | Slightly slower (resize overhead) |
| Methods | Limited | Rich (Sort, Find, etc.) |
| Type safety | Yes | Yes |

**Q: When would you use `Dictionary` over `List`?**
A: Use `Dictionary` when you need fast O(1) lookup by key. Use `List` when you need ordered data or access by index. For example, a user cache by ID → `Dictionary<int, User>`.

**Q: What happens if you add to a `List` while iterating it?**
```csharp
var list = new List<int> { 1, 2, 3 };
foreach (var item in list)
{
    list.Add(item * 2); // ❌ Throws InvalidOperationException
}
// Solution: iterate a copy
foreach (var item in list.ToList()) { ... }
```

---

## 6. LINQ

### Method Syntax (Master This First)

```csharp
var users = new List<User>
{
    new User { Id = 1, Name = "Alice", Age = 30, IsActive = true, Role = "Admin" },
    new User { Id = 2, Name = "Bob", Age = 25, IsActive = false, Role = "User" },
    new User { Id = 3, Name = "Charlie", Age = 35, IsActive = true, Role = "User" },
    new User { Id = 4, Name = "Diana", Age = 28, IsActive = true, Role = "Admin" },
};

// WHERE — filter
var activeUsers = users.Where(u => u.IsActive).ToList();

// SELECT — project/transform
var names = users.Select(u => u.Name).ToList(); // List<string>
var dtos = users.Select(u => new UserDto { Id = u.Id, Name = u.Name }); // transform

// ORDERBY
var sorted = users.OrderBy(u => u.Name).ToList();
var sortedDesc = users.OrderByDescending(u => u.Age).ToList();
var multiSort = users.OrderBy(u => u.Role).ThenBy(u => u.Name).ToList();

// FIRST / SINGLE
var first = users.First();                          // First element, throws if empty
var firstOrNull = users.FirstOrDefault();           // First or null
var alice = users.First(u => u.Name == "Alice");    // First matching
var byId = users.SingleOrDefault(u => u.Id == 1);  // Exactly one or null (throws if multiple)

// COUNT, ANY, ALL
int count = users.Count(u => u.IsActive);           // 3
bool hasAdmin = users.Any(u => u.Role == "Admin");  // true
bool allActive = users.All(u => u.IsActive);        // false

// GROUPBY
var byRole = users
    .GroupBy(u => u.Role)
    .Select(g => new { Role = g.Key, Count = g.Count(), Users = g.ToList() })
    .ToList();

// AGGREGATE — sum, min, max, average
double avgAge = users.Average(u => u.Age);          // 29.5
int totalAge = users.Sum(u => u.Age);               // 118
int oldest = users.Max(u => u.Age);                 // 35

// TAKE / SKIP — pagination
var page2 = users.Skip(10).Take(10).ToList();       // Items 11-20

// DISTINCT
var roles = users.Select(u => u.Role).Distinct().ToList(); // ["Admin", "User"]

// TODICTIONARY
var userById = users.ToDictionary(u => u.Id, u => u); // Dictionary<int, User>

// SELECTMANY — flatten nested collections
var allTags = posts.SelectMany(p => p.Tags).Distinct().ToList();

// CHAINING — most real LINQ looks like this
var result = users
    .Where(u => u.IsActive && u.Age > 25)
    .OrderBy(u => u.Name)
    .Select(u => new { u.Id, u.Name, u.Role })
    .Take(10)
    .ToList();
```

---

### Deferred vs Immediate Execution

This is critical when working with Entity Framework Core.

```csharp
var query = users.Where(u => u.IsActive); // ⚡ NOT executed yet — just a query definition

// Immediate execution — triggers actual execution
var list = query.ToList();          // Executes NOW
var count = query.Count();          // Executes NOW
var first = query.FirstOrDefault(); // Executes NOW
bool any = query.Any();             // Executes NOW

// In EF Core, deferred means the SQL is NOT sent until you materialize
IQueryable<User> dbQuery = _context.Users.Where(u => u.IsActive); // No SQL yet
dbQuery = dbQuery.OrderBy(u => u.Name);     // Still no SQL
var result = await dbQuery.ToListAsync();   // SQL sent NOW
```

---

### Practical LINQ — Real Patterns

```csharp
// Null-safe LINQ
List<User>? users = null;
var safe = users?.Where(u => u.IsActive).ToList() ?? new List<User>();

// Conditional filters (common in search APIs)
public IQueryable<User> BuildQuery(UserSearchDto filter)
{
    var query = _context.Users.AsQueryable();

    if (!string.IsNullOrEmpty(filter.Name))
        query = query.Where(u => u.Name.Contains(filter.Name));

    if (filter.Role != null)
        query = query.Where(u => u.Role == filter.Role);

    if (filter.IsActive.HasValue)
        query = query.Where(u => u.IsActive == filter.IsActive.Value);

    return query;
}
```

---

### Interview Questions — LINQ

**Q: What is the difference between `First()` and `Single()`?**

```csharp
var list = new List<int> { 1, 2, 2, 3 };

list.First(x => x == 2);    // Returns 2 (the first one) — OK if multiple
list.Single(x => x == 2);   // ❌ Throws — there are TWO items matching 2
list.Single(x => x == 1);   // Returns 1 — OK because exactly one match
list.Single(x => x == 9);   // ❌ Throws — no match
list.SingleOrDefault(x => x == 9); // null — no exception
```

**Q: What is the difference between `IEnumerable` and `IQueryable`?**

| Feature | IEnumerable | IQueryable |
|---------|-------------|------------|
| Execution | In-memory (C# code) | Translated to SQL (database) |
| Where filters | Load ALL, then filter | Filter AT DATABASE |
| Use for | In-memory lists | Entity Framework queries |

```csharp
// IQueryable — SQL: SELECT * FROM Users WHERE IsActive = 1
IQueryable<User> query = _context.Users.Where(u => u.IsActive); // Efficient

// IEnumerable — SQL: SELECT * FROM Users (loads everything!)
IEnumerable<User> slow = _context.Users.AsEnumerable().Where(u => u.IsActive); // ❌
```

---

## 7. Delegates, Events & Lambda Expressions

### Delegates

A delegate is a type that holds a reference to a method. Think of it as a typed function pointer.

```csharp
// Declare a delegate type
public delegate int MathOperation(int a, int b);

// Methods matching the signature
int Add(int a, int b) => a + b;
int Multiply(int a, int b) => a * b;

// Assign and invoke
MathOperation op = Add;
Console.WriteLine(op(3, 4)); // 7

op = Multiply;
Console.WriteLine(op(3, 4)); // 12

// Multicast delegate — invoke multiple methods
Action<string> logger = Console.WriteLine;
logger += (s) => File.AppendAllText("log.txt", s); // Add another target
logger("Hello"); // Calls both methods
```

---

### Built-in Delegate Types

Memorize these — they're everywhere in C# and ASP.NET.

```csharp
// Func<TInput, TOutput> — has a return value
Func<int, int> square = x => x * x;
Func<string, string, bool> startsWith = (str, prefix) => str.StartsWith(prefix);
Func<int, int, int> add = (a, b) => a + b;

Console.WriteLine(square(5));              // 25
Console.WriteLine(startsWith("hello", "he")); // true

// Action<T> — no return value (void)
Action<string> log = msg => Console.WriteLine($"[LOG] {msg}");
Action<int, int> printSum = (a, b) => Console.WriteLine(a + b);

log("Something happened");
printSum(3, 4); // 7

// Predicate<T> — returns bool (special case of Func<T, bool>)
Predicate<int> isEven = n => n % 2 == 0;
var evens = numbers.FindAll(isEven); // List.FindAll takes Predicate<T>
```

---

### Lambda Expressions

```csharp
// Expression lambda — single expression
Func<int, int> double1 = x => x * 2;

// Statement lambda — multiple statements
Func<int, int> double2 = x =>
{
    int result = x * 2;
    return result;
};

// Capturing variables (closures)
int multiplier = 3;
Func<int, int> multiply = x => x * multiplier; // Captures 'multiplier' from outer scope
Console.WriteLine(multiply(5)); // 15
multiplier = 10;
Console.WriteLine(multiply(5)); // 50 — captures the variable, not the value!
```

---

### Events

Events are a publisher-subscriber pattern built on delegates.

```csharp
public class OrderService
{
    // Declare an event using EventHandler
    public event EventHandler<OrderCompletedEventArgs>? OrderCompleted;

    public void CompleteOrder(Order order)
    {
        // ... process order ...

        // Raise the event (notify subscribers)
        OrderCompleted?.Invoke(this, new OrderCompletedEventArgs(order));
    }
}

public class OrderCompletedEventArgs : EventArgs
{
    public Order Order { get; }
    public OrderCompletedEventArgs(Order order) { Order = order; }
}

// Subscriber
public class EmailService
{
    public void Subscribe(OrderService orderService)
    {
        orderService.OrderCompleted += OnOrderCompleted; // Subscribe
    }

    private void OnOrderCompleted(object? sender, OrderCompletedEventArgs e)
    {
        Console.WriteLine($"Sending confirmation email for order {e.Order.Id}");
    }
}
```

---

### Interview Questions — Delegates

**Q: What is the difference between `Action`, `Func`, and `Predicate`?**
- `Action<T>` — takes parameters, returns `void`
- `Func<T, TResult>` — takes parameters, returns a value
- `Predicate<T>` — takes one parameter, returns `bool` (shorthand for `Func<T, bool>`)

**Q: What is a closure?**
A: A closure is a lambda that captures variables from its surrounding scope. The lambda holds a reference to the variable (not a copy), so changes to the variable are reflected.

**Q: What is the difference between `delegate` and `event`?**
A: An `event` is a delegate field restricted so that external classes can only subscribe (`+=`) or unsubscribe (`-=`) but cannot invoke it or replace it. This prevents outside code from firing events they don't own.

---

## 8. Exception Handling

### try / catch / finally

```csharp
public async Task<User> GetUserAsync(int id)
{
    try
    {
        var user = await _dbContext.Users.FindAsync(id);

        if (user == null)
            throw new NotFoundException($"User with ID {id} was not found.");

        return user;
    }
    catch (NotFoundException)
    {
        throw; // Re-throw — let caller handle it (don't wrap in new exception)
    }
    catch (DbException ex)
    {
        // Log and wrap in domain exception
        _logger.LogError(ex, "Database error fetching user {UserId}", id);
        throw new ServiceException("Failed to retrieve user.", ex); // innerException preserved
    }
    catch (Exception ex) when (ex is not OperationCanceledException)
    {
        // Exception filter — only catch if condition is true
        _logger.LogError(ex, "Unexpected error");
        throw;
    }
    finally
    {
        // Always runs — even if exception thrown or method returns
        // Good for cleanup: closing streams, releasing locks, etc.
        _logger.LogDebug("GetUserAsync completed for ID {UserId}", id);
    }
}
```

---

### Custom Exceptions

```csharp
// Base custom exception
public class AppException : Exception
{
    public int StatusCode { get; }

    public AppException(string message, int statusCode = 500)
        : base(message)
    {
        StatusCode = statusCode;
    }

    public AppException(string message, Exception innerException, int statusCode = 500)
        : base(message, innerException)
    {
        StatusCode = statusCode;
    }
}

// Specific exceptions
public class NotFoundException : AppException
{
    public NotFoundException(string message) : base(message, 404) { }
}

public class ValidationException : AppException
{
    public List<string> Errors { get; }

    public ValidationException(List<string> errors)
        : base("Validation failed.", 400)
    {
        Errors = errors;
    }
}

public class UnauthorizedException : AppException
{
    public UnauthorizedException() : base("Unauthorized.", 401) { }
}

public class ForbiddenException : AppException
{
    public ForbiddenException() : base("Access denied.", 403) { }
}
```

---

### Exception Handling Best Practices

```csharp
// ✅ Catch specific exceptions first, general last
try { }
catch (NotFoundException ex) { }  // Specific first
catch (AppException ex) { }       // Then parent
catch (Exception ex) { }          // General last

// ❌ Never swallow exceptions silently
try { riskyOperation(); }
catch (Exception) { }  // BAD — hides bugs

// ✅ Always log before swallowing (if you must)
try { riskyOperation(); }
catch (Exception ex) { _logger.LogError(ex, "Operation failed"); }

// ❌ Don't use exceptions for flow control
try { int n = int.Parse(input); }
catch (FormatException) { /* input was not a number */ } // BAD — use TryParse

// ✅ Use TryParse pattern
if (int.TryParse(input, out int n))
{
    // use n
}
```

---

### Interview Questions — Exception Handling

**Q: What is the difference between `throw` and `throw ex`?**

```csharp
catch (Exception ex)
{
    throw;    // ✅ Re-throws preserving original stack trace
    throw ex; // ❌ Resets stack trace to this line — loses original location
}
```

**Q: What is the `when` clause in catch?**
```csharp
catch (HttpException ex) when (ex.StatusCode == 404)
{
    // Only catches HttpException with StatusCode 404
    // Other HttpExceptions propagate normally
}
```

**Q: What is the difference between `finally` and a `using` statement?**
```csharp
// using — automatically calls Dispose() when scope exits
using (var stream = new FileStream("file.txt", FileMode.Open))
{
    // stream is automatically disposed here — even if exception occurs
}

// Modern using declaration (C# 8+)
using var stream = new FileStream("file.txt", FileMode.Open);
// Disposed at end of enclosing scope
```

---

## 9. Asynchronous Programming

### The Basics

Async programming allows your app to do other work while waiting for I/O (database, HTTP, file). In ASP.NET, this frees up threads to handle more requests.

```csharp
// Synchronous — thread is BLOCKED waiting
public User GetUser(int id)
{
    Thread.Sleep(2000); // Simulates DB call — thread is idle but occupied
    return new User { Id = id };
}

// Asynchronous — thread is RELEASED while waiting
public async Task<User> GetUserAsync(int id)
{
    await Task.Delay(2000); // Thread is released to handle other requests
    return new User { Id = id };
}

// Calling async methods — always await
public async Task<IActionResult> GetProfile(int id)
{
    var user = await _userService.GetUserAsync(id); // Await the task
    return Ok(user);
}
```

---

### Task Return Types

```csharp
// Task<T> — async operation returning a value
public async Task<string> GetDataAsync()
{
    await Task.Delay(100);
    return "data";
}

// Task — async operation returning void equivalent
public async Task SaveDataAsync(string data)
{
    await Task.Delay(100);
    // No return needed
}

// ValueTask<T> — lightweight Task, use for frequently called methods
// that are often synchronous (avoids heap allocation)
public async ValueTask<int> GetCachedCountAsync()
{
    if (_cache.TryGet("count", out int count))
        return count; // Returns synchronously — no heap allocation

    return await _db.Users.CountAsync(); // Async path
}

// IAsyncEnumerable<T> — async streaming (C# 8+)
public async IAsyncEnumerable<User> StreamUsersAsync()
{
    await foreach (var user in _dbContext.Users.AsAsyncEnumerable())
    {
        yield return user;
    }
}
```

---

### Concurrency Patterns

```csharp
// Run tasks SEQUENTIALLY — total time = sum of each task
var user = await GetUserAsync(1);       // Wait for this...
var orders = await GetOrdersAsync(1);   // Then wait for this

// Run tasks CONCURRENTLY — total time = max of all tasks
var userTask = GetUserAsync(1);         // Start both...
var ordersTask = GetOrdersAsync(1);     // ...at the same time
await Task.WhenAll(userTask, ordersTask); // Wait for both

var user = await userTask;
var orders = await ordersTask;

// WhenAny — continue as soon as the first task completes
var firstCompleted = await Task.WhenAny(task1, task2, task3);

// Cancellation — critical for ASP.NET (client disconnects, timeouts)
public async Task<User> GetUserAsync(int id, CancellationToken cancellationToken = default)
{
    return await _dbContext.Users
        .FirstOrDefaultAsync(u => u.Id == id, cancellationToken);
}

// In controller — ASP.NET passes CancellationToken automatically
[HttpGet("{id}")]
public async Task<IActionResult> GetUser(int id, CancellationToken cancellationToken)
{
    var user = await _userService.GetUserAsync(id, cancellationToken);
    return Ok(user);
}
```

---

### Common Async Mistakes

```csharp
// ❌ Deadlock — NEVER use .Result or .Wait() in ASP.NET
var user = _userService.GetUserAsync(1).Result; // DEADLOCK in ASP.NET!
_userService.SaveAsync(user).Wait();             // DEADLOCK!

// ✅ Always await
var user = await _userService.GetUserAsync(1);

// ❌ async void — exceptions are unhandled, can crash app
public async void LoadData() // BAD (except for event handlers)
{
    await Task.Delay(100);
    throw new Exception(); // This crashes the process!
}

// ✅ async Task
public async Task LoadDataAsync()
{
    await Task.Delay(100);
}

// ❌ Fire and forget without handling exceptions
_ = SendEmailAsync(); // Exceptions are silently swallowed

// ✅ If you must fire-and-forget, handle the exception
_ = SendEmailAsync().ContinueWith(t =>
    _logger.LogError(t.Exception, "Email failed"), TaskContinuationOptions.OnlyOnFaulted);
```

---

### Interview Questions — Async

**Q: What is the difference between `Task.Run()` and `async/await`?**

```csharp
// Task.Run — offloads CPU-bound work to a thread pool thread
var result = await Task.Run(() => DoHeavyCalculation()); // Good for CPU work

// async/await — for I/O-bound work (DB, HTTP, file)
var user = await _dbContext.Users.FindAsync(id); // No extra thread needed!
```

**Q: What does `ConfigureAwait(false)` do?**
A: By default, `await` resumes on the original synchronization context (e.g., the ASP.NET request context). `ConfigureAwait(false)` tells the runtime to resume on any available thread — used in library code to avoid deadlocks and improve performance. In ASP.NET Core controllers and services, it's generally not needed.

**Q: Why can't you make the `Main` method async in old .NET?**
A: You can in modern C# — `static async Task Main(string[] args)` is supported since C# 7.1.

---

## 10. Dependency Injection

### The Problem

```csharp
// ❌ Tight coupling — OrderService creates its own dependencies
public class OrderService
{
    private readonly EmailService _emailService = new EmailService("smtp.gmail.com");
    private readonly OrderRepository _repo = new OrderRepository(new DbContext());

    // Problems:
    // - Can't test without sending real emails
    // - Can't swap EmailService for SmsService
    // - Can't mock the database
}
```

### The Solution — Constructor Injection

```csharp
// ✅ Loose coupling — dependencies are injected
public class OrderService
{
    private readonly IEmailService _emailService;
    private readonly IOrderRepository _repo;
    private readonly ILogger<OrderService> _logger;

    // Dependencies come from outside — this class doesn't know or care about implementations
    public OrderService(
        IEmailService emailService,
        IOrderRepository repo,
        ILogger<OrderService> logger)
    {
        _emailService = emailService;
        _repo = repo;
        _logger = logger;
    }

    public async Task PlaceOrderAsync(Order order)
    {
        await _repo.SaveAsync(order);
        await _emailService.SendAsync(order.UserEmail, "Order Confirmed", $"Order #{order.Id} placed.");
        _logger.LogInformation("Order {OrderId} placed for {Email}", order.Id, order.UserEmail);
    }
}
```

### Registering Services in ASP.NET Core

```csharp
// Program.cs
var builder = WebApplication.CreateBuilder(args);

// Transient — new instance every time it's requested
builder.Services.AddTransient<IEmailService, EmailService>();

// Scoped — one instance per HTTP request (most common for services)
builder.Services.AddScoped<IOrderService, OrderService>();
builder.Services.AddScoped<IOrderRepository, OrderRepository>();

// Singleton — one instance for the entire application lifetime
builder.Services.AddSingleton<ICacheService, MemoryCacheService>();
builder.Services.AddSingleton<IConfiguration>(builder.Configuration);

// Register with a factory
builder.Services.AddScoped<IPaymentService>(provider =>
{
    var config = provider.GetRequiredService<IConfiguration>();
    return new StripePaymentService(config["Stripe:SecretKey"]);
});
```

---

### Service Lifetimes — Detailed

```csharp
// ✅ Correct — shorter lifetimes can depend on longer ones
Singleton → depends on → Singleton
Scoped    → depends on → Scoped or Singleton
Transient → depends on → Transient, Scoped, or Singleton

// ❌ Wrong — NEVER inject Scoped into Singleton (Captive Dependency)
public class CacheService // Singleton
{
    private readonly IOrderRepository _repo; // Scoped — PROBLEM!
    // _repo is created once and the scoped instance never changes
    // It will use a stale DB context after the first request!
}
```

---

### Interview Questions — DI

**Q: What is the difference between Scoped, Transient, and Singleton?**

| Lifetime | Created | Shared | Use For |
|----------|---------|--------|---------|
| Singleton | Once | Across all requests | Config, caches, loggers |
| Scoped | Per request | Within one request | DB context, services |
| Transient | Every injection | Never shared | Lightweight utilities |

**Q: What is the Service Locator pattern and why is it considered an anti-pattern?**
```csharp
// ❌ Service Locator — dependencies are hidden, hard to test
public class OrderService
{
    public void Process()
    {
        var emailService = ServiceLocator.Get<IEmailService>(); // Hidden dependency!
    }
}

// ✅ Constructor injection — dependencies are visible, testable
public class OrderService
{
    public OrderService(IEmailService emailService) { } // Explicit
}
```

---

## 11. Records, Structs & Modern C# Features

### Records (C# 9+)

Records are immutable reference types, perfect for DTOs and value objects.

```csharp
// Positional record — concise syntax
public record UserDto(int Id, string Name, string Email);

// Usage
var user = new UserDto(1, "Miraj", "miraj@example.com");
var updated = user with { Name = "Updated Name" }; // Non-destructive mutation

// Records have value equality by default
var a = new UserDto(1, "Miraj", "miraj@example.com");
var b = new UserDto(1, "Miraj", "miraj@example.com");
Console.WriteLine(a == b); // true — value equality (classes would be false)

// Record class — explicit (same as record)
public record class CreateOrderRequest(int UserId, List<int> ProductIds, string ShippingAddress);

// Record struct — value type record
public record struct Point(double X, double Y);
```

---

### Init-only Properties

```csharp
public class AppConfig
{
    // Can be set during object initialization, then becomes read-only
    public string ConnectionString { get; init; } = string.Empty;
    public int MaxRetries { get; init; } = 3;
    public bool IsProduction { get; init; }
}

// Valid — setting during initialization
var config = new AppConfig
{
    ConnectionString = "Server=localhost;...",
    MaxRetries = 5,
    IsProduction = true
};

// Invalid — setting after initialization
config.ConnectionString = "other"; // ❌ Compile error
```

---

### Pattern Matching

```csharp
// Type patterns
object shape = new Circle(5.0);

string description = shape switch
{
    Circle c => $"Circle with radius {c.Radius}",
    Rectangle r => $"Rectangle {r.Width}x{r.Height}",
    null => "No shape",
    _ => "Unknown shape"
};

// Property patterns
var discount = order switch
{
    { Total: > 1000, IsPremiumMember: true } => 0.20m,
    { Total: > 500 }                          => 0.10m,
    { IsPremiumMember: true }                 => 0.05m,
    _                                         => 0m
};

// Tuple patterns
string GetQuadrant(int x, int y) => (x, y) switch
{
    (> 0, > 0) => "Q1",
    (< 0, > 0) => "Q2",
    (< 0, < 0) => "Q3",
    (> 0, < 0) => "Q4",
    _           => "On axis"
};

// List patterns (C# 11+)
int[] arr = { 1, 2, 3 };
bool match = arr is [1, 2, 3];       // true
bool starts = arr is [1, ..];        // true — starts with 1
bool ends = arr is [.., 3];          // true — ends with 3
```

---

### Tuples

```csharp
// Return multiple values
public (bool IsValid, List<string> Errors) Validate(RegisterDto dto)
{
    var errors = new List<string>();

    if (string.IsNullOrEmpty(dto.Email)) errors.Add("Email is required");
    if (dto.Password.Length < 8) errors.Add("Password must be at least 8 characters");

    return (errors.Count == 0, errors);
}

// Destructuring
var (isValid, errors) = Validate(dto);
if (!isValid)
    return BadRequest(errors);

// Named tuple elements
(string First, string Last) SplitName(string fullName)
{
    var parts = fullName.Split(' ');
    return (parts[0], parts.Length > 1 ? parts[1] : "");
}

var name = SplitName("John Doe");
Console.WriteLine(name.First); // "John"
Console.WriteLine(name.Last);  // "Doe"
```

---

### Span<T> & Memory (Performance)

```csharp
// Span<T> — stack-allocated slice, zero-copy, no heap allocation
string input = "Hello, World!";
ReadOnlySpan<char> span = input.AsSpan();

ReadOnlySpan<char> hello = span.Slice(0, 5);  // "Hello" — no string allocation
bool hasComma = span.Contains(',');

// Practical use — parsing without allocations
ReadOnlySpan<char> csv = "10,20,30".AsSpan();
int commaIndex = csv.IndexOf(',');
ReadOnlySpan<char> first = csv.Slice(0, commaIndex); // "10"
int value = int.Parse(first); // Parse without allocating a string
```

---

### Interview Questions — Modern C#

**Q: What is the difference between a `record` and a `class`?**

| Feature | class | record |
|---------|-------|--------|
| Equality | Reference (same object) | Value (same data) |
| Immutability | Mutable by default | Immutable by default |
| `ToString()` | Type name | Property values |
| `with` expression | ❌ | ✅ |
| Inheritance | ✅ | ✅ (record from record) |
| Use for | Behavior + state | Data transfer, value objects |

**Q: What is the difference between `struct` and `class`?**

```csharp
// struct — value type, lives on stack, copied on assignment
public struct Point { public int X; public int Y; }

var p1 = new Point { X = 1, Y = 2 };
var p2 = p1; // COPY
p2.X = 99;
Console.WriteLine(p1.X); // 1 — unaffected

// Use struct for: small data (<16 bytes), frequently created/destroyed, no inheritance needed
// Examples: Point, Color, DateTime, Guid
```

---

## 12. JSON Serialization & File I/O

### System.Text.Json

```csharp
using System.Text.Json;
using System.Text.Json.Serialization;

public class User
{
    public int Id { get; set; }

    [JsonPropertyName("full_name")]          // Maps to "full_name" in JSON
    public string Name { get; set; }

    [JsonIgnore]                             // Excluded from serialization
    public string PasswordHash { get; set; }

    [JsonConverter(typeof(JsonStringEnumConverter))] // Enum as string
    public UserRole Role { get; set; }
}

// Serialization options (configure once, reuse)
var options = new JsonSerializerOptions
{
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase,   // PascalCase → camelCase
    WriteIndented = true,                                 // Pretty print
    DefaultIgnoreCondition = JsonIgnoreCondition.WhenWritingNull, // Skip nulls
    Converters = { new JsonStringEnumConverter() }        // Enums as strings
};

// Serialize
var user = new User { Id = 1, Name = "Miraj", Role = UserRole.Admin };
string json = JsonSerializer.Serialize(user, options);
// {"id":1,"full_name":"Miraj","role":"Admin"}

// Deserialize
string incoming = """{"id":1,"full_name":"Miraj","role":"Admin"}""";
User parsed = JsonSerializer.Deserialize<User>(incoming, options);

// Deserialize unknown structure
using var doc = JsonDocument.Parse(json);
JsonElement root = doc.RootElement;
int id = root.GetProperty("id").GetInt32();
```

---

### File I/O

```csharp
// Read
string text = await File.ReadAllTextAsync("data.txt");
string[] lines = await File.ReadAllLinesAsync("data.txt");
byte[] bytes = await File.ReadAllBytesAsync("image.png");

// Write
await File.WriteAllTextAsync("output.txt", "Hello, World!");
await File.WriteAllLinesAsync("output.txt", new[] { "Line 1", "Line 2" });
await File.WriteAllBytesAsync("copy.png", bytes);

// Append
await File.AppendAllTextAsync("log.txt", $"[{DateTime.Now}] Event logged\n");

// Check and create
if (!File.Exists("config.json"))
    await File.WriteAllTextAsync("config.json", "{}");

Directory.CreateDirectory("uploads"); // Creates all missing directories

// Stream — for large files (don't load all into memory)
await using var readStream = new FileStream("large.csv", FileMode.Open, FileAccess.Read);
await using var writeStream = new FileStream("output.csv", FileMode.Create, FileAccess.Write);
await readStream.CopyToAsync(writeStream);

// Path manipulation
string dir = Path.GetDirectoryName("C:/uploads/image.png"); // "C:/uploads"
string file = Path.GetFileName("C:/uploads/image.png");     // "image.png"
string ext = Path.GetExtension("image.png");                // ".png"
string combined = Path.Combine("uploads", "2024", "image.png"); // Cross-platform safe
```

---

### Interview Questions — Serialization

**Q: What is the difference between `System.Text.Json` and `Newtonsoft.Json`?**

| Feature | System.Text.Json | Newtonsoft.Json |
|---------|-----------------|----------------|
| Performance | Faster, less allocation | Slower |
| Built-in | Yes (.NET Core 3+) | NuGet package |
| Features | Less | More (dynamic, LINQ to JSON) |
| Default in ASP.NET Core | Yes | No (must configure) |

**Q: How do you handle circular references in JSON serialization?**
```csharp
// Option 1 — ignore cycles
var options = new JsonSerializerOptions
{
    ReferenceHandler = ReferenceHandler.IgnoreCycles
};

// Option 2 — use DTOs instead of serializing EF entities directly (best practice)
```

---

## 13. Attributes & Reflection

### Built-in Attributes

```csharp
// Data Annotations — used in ASP.NET model validation
public class RegisterDto
{
    [Required(ErrorMessage = "Email is required")]
    [EmailAddress]
    [StringLength(255)]
    public string Email { get; set; }

    [Required]
    [MinLength(8, ErrorMessage = "Password must be at least 8 characters")]
    [MaxLength(100)]
    public string Password { get; set; }

    [Range(18, 120, ErrorMessage = "Age must be between 18 and 120")]
    public int Age { get; set; }

    [RegularExpression(@"^\+?[1-9]\d{9,14}$", ErrorMessage = "Invalid phone number")]
    public string? Phone { get; set; }

    [Compare("Password", ErrorMessage = "Passwords do not match")]
    public string ConfirmPassword { get; set; }
}

// ASP.NET route & action attributes
[ApiController]
[Route("api/[controller]")]
public class UsersController : ControllerBase
{
    [HttpGet("{id:int}")]
    [Authorize]
    [ProducesResponseType(typeof(UserDto), StatusCodes.Status200OK)]
    [ProducesResponseType(StatusCodes.Status404NotFound)]
    public async Task<IActionResult> GetUser(int id) { ... }
}
```

---

### Custom Attributes

```csharp
// Define
[AttributeUsage(AttributeTargets.Property | AttributeTargets.Field)]
public class MustBePositiveAttribute : ValidationAttribute
{
    public MustBePositiveAttribute() : base("{0} must be a positive number.") { }

    protected override ValidationResult? IsValid(object? value, ValidationContext context)
    {
        if (value is IComparable comparable && comparable.CompareTo(0) > 0)
            return ValidationResult.Success;

        return new ValidationResult(FormatErrorMessage(context.DisplayName));
    }
}

// Use
public class ProductDto
{
    [MustBePositive]
    public decimal Price { get; set; }

    [MustBePositive]
    public int Stock { get; set; }
}
```

---

### Reflection

```csharp
using System.Reflection;

// Get type info at runtime
Type type = typeof(User);
Console.WriteLine(type.Name);       // "User"
Console.WriteLine(type.Namespace);  // "MyApp.Models"

// Get properties
var properties = type.GetProperties();
foreach (var prop in properties)
{
    Console.WriteLine($"{prop.Name}: {prop.PropertyType.Name}");
}

// Get and set values dynamically
var user = new User { Id = 1, Name = "Miraj" };
PropertyInfo? nameProp = type.GetProperty("Name");
string? name = nameProp?.GetValue(user) as string; // "Miraj"
nameProp?.SetValue(user, "Updated");               // user.Name = "Updated"

// Check for attributes
var emailProp = typeof(RegisterDto).GetProperty("Email");
bool hasRequired = emailProp?.IsDefined(typeof(RequiredAttribute), false) ?? false;

// Create instance dynamically
var instance = Activator.CreateInstance(type); // Calls parameterless constructor

// Invoke method dynamically
MethodInfo? method = type.GetMethod("Speak");
method?.Invoke(instance, null);
```

---

### Interview Questions — Attributes & Reflection

**Q: What are attributes used for?**
A: Attributes add metadata to code elements (classes, methods, properties). They're used for validation (`[Required]`), routing (`[HttpGet]`), authorization (`[Authorize]`), serialization (`[JsonIgnore]`), and more. Attributes are inert until something reads them via reflection.

**Q: What are the downsides of reflection?**
A: Reflection is slow (bypasses compile-time optimizations), breaks encapsulation (can access private members), and errors are discovered at runtime not compile time. Use source generators or compiled expressions as high-performance alternatives.

---

## 14. Namespaces & Project Structure

### Namespaces

```csharp
// Traditional namespace with braces
namespace MyApp.Services
{
    public class UserService { }
    public class OrderService { }
}

// File-scoped namespace (C# 10+) — preferred for single-class files
namespace MyApp.Services; // No braces, applies to entire file

public class UserService { }
```

---

### Global Usings (C# 10+)

```csharp
// GlobalUsings.cs — applied to all files in the project
global using System;
global using System.Collections.Generic;
global using System.Linq;
global using System.Threading.Tasks;
global using Microsoft.AspNetCore.Mvc;
global using MyApp.Models;
global using MyApp.DTOs;
```

---

### Recommended ASP.NET Project Structure

```
MyApp/
├── Controllers/          # HTTP endpoints
│   ├── UsersController.cs
│   └── OrdersController.cs
├── Services/             # Business logic
│   ├── Interfaces/
│   │   ├── IUserService.cs
│   │   └── IOrderService.cs
│   ├── UserService.cs
│   └── OrderService.cs
├── Repositories/         # Data access
│   ├── Interfaces/
│   │   └── IUserRepository.cs
│   └── UserRepository.cs
├── Models/               # EF Core entities
│   ├── User.cs
│   └── Order.cs
├── DTOs/                 # Request/Response objects
│   ├── User/
│   │   ├── CreateUserDto.cs
│   │   ├── UpdateUserDto.cs
│   │   └── UserResponseDto.cs
│   └── Order/
├── Middleware/           # Custom middleware
├── Filters/              # Action filters
├── Extensions/           # Extension methods, service registration
│   └── ServiceCollectionExtensions.cs
├── Exceptions/           # Custom exception classes
├── Helpers/              # Utilities, validators
├── Data/                 # DbContext, migrations
│   └── AppDbContext.cs
└── Program.cs
```

---

### Extension Methods

```csharp
// Define in a static class
public static class StringExtensions
{
    public static bool IsNullOrEmpty(this string? value) =>
        string.IsNullOrEmpty(value);

    public static string Truncate(this string value, int maxLength) =>
        value.Length <= maxLength ? value : value[..maxLength] + "...";

    public static string ToSlug(this string value) =>
        value.ToLower().Replace(" ", "-").Replace("_", "-");
}

// Use as if they're instance methods
string title = "Hello World";
bool isEmpty = title.IsNullOrEmpty();     // false
string short_ = title.Truncate(5);       // "Hello..."
string slug = title.ToSlug();            // "hello-world"

// Extension for IServiceCollection (common in ASP.NET)
public static class ServiceCollectionExtensions
{
    public static IServiceCollection AddApplicationServices(this IServiceCollection services)
    {
        services.AddScoped<IUserService, UserService>();
        services.AddScoped<IOrderService, OrderService>();
        services.AddSingleton<ICacheService, RedisCacheService>();
        return services;
    }
}

// In Program.cs
builder.Services.AddApplicationServices(); // Clean and readable
```

---

### Interview Questions — Namespaces & Structure

**Q: What is an extension method? What are the rules?**
A: Extension methods add methods to existing types without modifying them. Rules:
1. Must be in a `static` class
2. Must be a `static` method
3. First parameter must be the type to extend, preceded by `this`
4. Cannot access private members

**Q: What is the difference between a namespace and an assembly?**
A: A namespace is a logical grouping of types within code (like a folder for types). An assembly is a compiled `.dll` or `.exe` file — the physical deployment unit. One assembly can contain multiple namespaces, and one namespace can span multiple assemblies.

---

## Quick Reference — Common Interview Topics

### Most Frequently Asked Questions

| Topic | Key Points |
|-------|------------|
| Value vs Reference types | Stack vs Heap, copy vs reference, boxing/unboxing |
| Interface vs Abstract class | Contract vs shared behavior, multiple vs single inheritance |
| async/await | I/O-bound, don't block with .Result, CancellationToken |
| LINQ deferred execution | IQueryable SQL translation, materialize with ToList() |
| DI lifetimes | Scoped=per request, Singleton=app lifetime, avoid captive dependency |
| Generics vs Object | Type safety, no boxing, compile-time checking |
| `throw` vs `throw ex` | Preserve vs reset stack trace |
| Records vs Classes | Value equality vs reference equality, immutability |

### C# Version Cheat Sheet

| Version | Key Features |
|---------|-------------|
| C# 6 | String interpolation, null-conditional `?.`, `nameof()` |
| C# 7 | Tuples, pattern matching, `out` variables, local functions |
| C# 8 | Nullable reference types, switch expressions, `using` declarations, `IAsyncEnumerable` |
| C# 9 | Records, init-only, top-level statements, pattern matching improvements |
| C# 10 | File-scoped namespaces, global usings, record structs |
| C# 11 | Raw string literals, list patterns, required members |
| C# 12 | Primary constructors for classes, collection expressions |

---

*Good luck with your interviews! The best preparation is writing real code — build a small ASP.NET API using all these concepts together.*
