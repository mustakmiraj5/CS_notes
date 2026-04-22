int a = 10;
int b = a;
b = 20;
Console.WriteLine(a); // a is unchanged.

var list1 = new List<int> { 1, 2, 3 };
var list2 = list1;
list2.Add(4);
Console.WriteLine(string.Join(", ", list1)); // list1 is changed because list2 is a reference to the same list.
