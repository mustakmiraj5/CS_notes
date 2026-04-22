// int age = null; // This will cause a compile-time error because 'int' is a non-nullable value type and cannot be assigned null.
// To allow 'age' to be null, we can use a nullable type
int? age = null;

if (age.HasValue) // we can check if 'age' has a value using the 'HasValue' property
{
    Console.WriteLine($"Age is {age.Value}");
}
else
{
    Console.WriteLine("Age is not specified.");
}

// use 0 as a default value if 'age' is null
int ageValue = age ?? 0; // the null-coalescing operator '??'
Console.WriteLine($"Age value is {ageValue}");

string? name = null; // 'string' is a reference type and can be assigned null
int? length = name?.Length; // using the null-conditional operator '?.' to safely access the Length property
Console.WriteLine($"Name length is {length}"); // this will print "Name length is " because 'length' is null
