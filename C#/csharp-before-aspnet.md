# C# Topics to Learn Before ASP.NET Backend

> This guide covers all the C# fundamentals you need to be comfortable with before diving into ASP.NET Core backend development. Each section explains *why* it matters for ASP.NET, not just *what* it is.

---

## 1. C# Language Basics

### Variables, Data Types & Type System
- Value types (`int`, `float`, `bool`, `struct`, `enum`) vs Reference types (`class`, `string`, `array`)
- Nullable types (`int?`, `string?`) — critical for working with database results and HTTP inputs
- Type casting and `as`/`is` operators
- `var` keyword and type inference

### Operators & Control Flow
- Arithmetic, logical, comparison, and bitwise operators
- `if / else if / else`, `switch` expressions (modern C# pattern matching)
- Ternary operator `? :`
- Null-coalescing operators `??` and `??=`
- Null-conditional operator `?.` — used constantly in ASP.NET models

### Strings
- String interpolation (`$"Hello {name}"`)
- `string.Format()`, `StringBuilder`
- Common string methods: `Contains`, `StartsWith`, `Trim`, `Split`, `Replace`, `ToLower`
- `@` verbatim strings (useful for file paths, SQL strings)

---

## 2. Object-Oriented Programming (OOP)

This is the **most important** section. ASP.NET is built entirely around OOP concepts.

### Classes & Objects
- Defining classes with fields, properties, and methods
- Constructors (default, parameterized, `this()` chaining)
- `static` vs instance members
- `readonly` and `const`
- Object initializers `new User { Name = "Ali" }`

### Properties
```csharp
// Auto-property
public string Name { get; set; }

// Read-only property
public string FullName => $"{FirstName} {LastName}";

// Property with validation
private int _age;
public int Age
{
    get => _age;
    set => _age = value >= 0 ? value : throw new ArgumentException("Age cannot be negative");
}
```
Properties are used in every ASP.NET model, DTO, and entity.

### Encapsulation
- Access modifiers: `public`, `private`, `protected`, `internal`, `protected internal`
- Why hiding internal state matters in service/repository layers

### Inheritance
- `base` class and derived classes
- `override` and `virtual` methods
- `abstract` classes vs concrete classes
- `sealed` keyword

### Interfaces
```csharp
public interface IEmailService
{
    Task SendAsync(string to, string subject, string body);
}
```
**Interfaces are the backbone of ASP.NET dependency injection.** You will define interfaces for services, repositories, and utilities constantly.

### Polymorphism
- Method overriding
- Interface-based polymorphism
- Why this enables testable, swappable components in ASP.NET

### Abstract Classes vs Interfaces
- When to use `abstract class` (shared base behavior) vs `interface` (contract definition)
- Implementing multiple interfaces

---

## 3. Collections & Generics

### Core Collections
- `Array` — fixed size, fast access
- `List<T>` — dynamic list, most commonly used
- `Dictionary<TKey, TValue>` — key-value pairs, used for lookups and caching
- `HashSet<T>` — unique items
- `Queue<T>` / `Stack<T>`
- `IEnumerable<T>`, `ICollection<T>`, `IList<T>` — interface hierarchy

### Generics
```csharp
// Generic method
public T GetById<T>(int id) where T : class { ... }

// Generic class
public class ApiResponse<T>
{
    public T Data { get; set; }
    public string Message { get; set; }
    public bool Success { get; set; }
}
```
You'll write generic response wrappers, repositories, and services in every ASP.NET project.

### Generic Constraints
- `where T : class` — reference types only
- `where T : new()` — must have parameterless constructor
- `where T : IEntity` — must implement interface

---

## 4. LINQ (Language Integrated Query)

LINQ is **essential** for ASP.NET + Entity Framework. You will use it every day.

### Method Syntax (Preferred in ASP.NET)
```csharp
var activeUsers = users
    .Where(u => u.IsActive)
    .OrderBy(u => u.Name)
    .Select(u => new { u.Id, u.Name })
    .ToList();
```

### Key LINQ Methods to Master
| Method | Purpose |
|--------|---------|
| `Where()` | Filter |
| `Select()` | Project/transform |
| `FirstOrDefault()` | Get first or null |
| `SingleOrDefault()` | Get exactly one or null |
| `OrderBy()` / `OrderByDescending()` | Sort |
| `GroupBy()` | Group data |
| `Any()` / `All()` | Existence checks |
| `Count()` / `Sum()` / `Average()` | Aggregates |
| `Include()` | EF Core eager loading |
| `ToList()` / `ToArray()` | Materialize |
| `ToDictionary()` | Convert to dictionary |

### Deferred vs Immediate Execution
- Understand that LINQ queries on `IQueryable` (EF Core) are not executed until materialized
- This affects how you chain queries and when database calls happen

---

## 5. Delegates, Events & Lambda Expressions

### Lambda Expressions
```csharp
// Expression lambda
Func<int, int> square = x => x * x;

// Statement lambda
Action<string> log = message => { Console.WriteLine(message); };
```

### Built-in Delegate Types
- `Func<T, TResult>` — takes input, returns output
- `Action<T>` — takes input, returns void
- `Predicate<T>` — returns bool

### Why This Matters for ASP.NET
- Middleware pipeline uses `RequestDelegate` (a delegate)
- LINQ uses `Func<T, bool>` for predicates
- Event-driven patterns in SignalR

---

## 6. Exception Handling

ASP.NET has global exception handling middleware, but you must understand the fundamentals.

```csharp
try
{
    var user = await _userService.GetByIdAsync(id);
    if (user == null) throw new NotFoundException($"User {id} not found");
}
catch (NotFoundException ex)
{
    // Handle specific exception
    return NotFound(ex.Message);
}
catch (Exception ex)
{
    // Handle unexpected errors
    _logger.LogError(ex, "Unexpected error");
    return StatusCode(500);
}
finally
{
    // Always runs — used for cleanup
}
```

### Custom Exceptions
```csharp
public class NotFoundException : Exception
{
    public NotFoundException(string message) : base(message) { }
}
```
You'll create custom exception types (e.g., `NotFoundException`, `UnauthorizedException`) that map to HTTP status codes.

---

## 7. Asynchronous Programming (async/await)

This is **critical**. All modern ASP.NET code is async. Every controller action, service method, and DB call uses `async/await`.

### Core Concepts
```csharp
// Async method that returns data
public async Task<User> GetUserAsync(int id)
{
    return await _dbContext.Users.FindAsync(id);
}

// Async method that returns nothing
public async Task DeleteUserAsync(int id)
{
    var user = await _dbContext.Users.FindAsync(id);
    _dbContext.Users.Remove(user);
    await _dbContext.SaveChangesAsync();
}

// Calling async methods
var user = await GetUserAsync(1);
```

### Task-Based Patterns
- `Task` — represents an async operation
- `Task<T>` — async operation that returns a value
- `await` — suspends execution until the task completes
- `async` — marks a method as asynchronous

### Common Pitfalls
- Never use `.Result` or `.Wait()` on Tasks in ASP.NET — causes deadlocks
- Always `await` async calls, don't fire-and-forget unless intentional
- `ConfigureAwait(false)` in library code

### Parallel & Concurrent Tasks
```csharp
// Run multiple tasks concurrently
var task1 = GetUsersAsync();
var task2 = GetProductsAsync();
await Task.WhenAll(task1, task2);

var users = await task1;
var products = await task2;
```

---

## 8. Dependency Injection (DI) Concepts

ASP.NET has a built-in DI container. Before using it, understand the underlying principle.

### The Problem DI Solves
```csharp
// ❌ Tight coupling — hard to test, hard to swap implementations
public class OrderService
{
    private EmailService _emailService = new EmailService(); // concrete dependency
}

// ✅ Loose coupling — inject the dependency
public class OrderService
{
    private readonly IEmailService _emailService;

    public OrderService(IEmailService emailService)
    {
        _emailService = emailService;
    }
}
```

### Service Lifetimes (used directly in ASP.NET DI)
| Lifetime | Created | Destroyed | Use For |
|----------|---------|-----------|---------|
| `Singleton` | App start | App shutdown | Config, caches |
| `Scoped` | Per HTTP request | End of request | DB contexts, services |
| `Transient` | Every time requested | After use | Lightweight, stateless |

---

## 9. Records, Structs & Modern C# Features

### Records (C# 9+)
```csharp
// Immutable data carrier — perfect for DTOs in ASP.NET
public record CreateUserDto(string Name, string Email, string Password);

// With expression for non-destructive mutation
var updated = dto with { Name = "New Name" };
```

### Pattern Matching (C# 8+)
```csharp
var result = statusCode switch
{
    200 => "OK",
    404 => "Not Found",
    500 => "Server Error",
    _ => "Unknown"
};

// Type pattern
if (exception is NotFoundException notFound)
{
    return NotFound(notFound.Message);
}
```

### Tuples
```csharp
// Return multiple values without creating a class
public (bool Success, string Message) ValidateUser(User user)
{
    if (string.IsNullOrEmpty(user.Email))
        return (false, "Email is required");
    return (true, "Valid");
}

var (success, message) = ValidateUser(user);
```

### Init-only Properties (C# 9+)
```csharp
public class AppSettings
{
    public string ConnectionString { get; init; } // Set once during initialization
    public int Port { get; init; }
}
```

---

## 10. File I/O & Serialization

### JSON Serialization
```csharp
using System.Text.Json;

// Serialize
string json = JsonSerializer.Serialize(user);

// Deserialize
var user = JsonSerializer.Deserialize<User>(json);

// With options
var options = new JsonSerializerOptions
{
    PropertyNamingPolicy = JsonNamingPolicy.CamelCase,
    WriteIndented = true
};
```
ASP.NET uses `System.Text.Json` (or Newtonsoft.Json) for all request/response serialization.

### File Operations
```csharp
// Read
string content = await File.ReadAllTextAsync("path/to/file.txt");

// Write
await File.WriteAllTextAsync("path/to/file.txt", content);

// Check existence
bool exists = File.Exists("path/to/file.txt");
```

---

## 11. Attributes & Reflection Basics

### Attributes
```csharp
// Built-in attributes used constantly in ASP.NET
[Required]
[StringLength(100)]
[EmailAddress]
public string Email { get; set; }

[HttpGet("{id}")]
[Authorize(Roles = "Admin")]
public async Task<IActionResult> GetUser(int id) { ... }
```

### Creating Custom Attributes
```csharp
[AttributeUsage(AttributeTargets.Property)]
public class NoSpecialCharsAttribute : ValidationAttribute
{
    protected override ValidationResult IsValid(object value, ValidationContext context)
    {
        // validation logic
    }
}
```

---

## 12. Namespaces & Project Structure

```csharp
namespace MyApp.Services
{
    public class UserService : IUserService
    {
        // ...
    }
}
```

### File-scoped Namespaces (C# 10+)
```csharp
namespace MyApp.Services; // No braces needed

public class UserService { }
```

### `using` Directives & Global Usings (C# 10+)
```csharp
// GlobalUsings.cs
global using Microsoft.AspNetCore.Mvc;
global using MyApp.Models;
```

---

## Learning Roadmap

Follow this order for the most efficient path to ASP.NET readiness:

```
1. Basics (variables, control flow, strings)
      ↓
2. OOP (classes, interfaces, inheritance)
      ↓
3. Collections & Generics
      ↓
4. Exception Handling
      ↓
5. async/await
      ↓
6. LINQ
      ↓
7. Dependency Injection concepts
      ↓
8. Modern C# features (records, pattern matching)
      ↓
✅ Ready for ASP.NET Core
```

---

## Recommended Practice Projects

Before starting ASP.NET, build these small C# console apps:

1. **Student Grade Manager** — practice OOP, collections, LINQ
2. **File-based Todo App** — practice file I/O, JSON serialization
3. **Simple HTTP Client** — practice `HttpClient`, async/await, JSON deserialization
4. **Mini DI Container** — build a tiny IoC container from scratch to deeply understand DI

---

> **Note for ASP.NET Core specifically:** The most important topics are **OOP (especially interfaces)**, **async/await**, **LINQ**, and **Dependency Injection concepts**. If you're solid on those four, you'll pick up ASP.NET very quickly.
