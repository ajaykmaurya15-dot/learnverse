P = []
def page(title, version, concept, flow, code, output, out_type="terminal",
         level=None, refs=None):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type,
                  level=level, refs=refs or []))

# "learn more" link helpers (every URL below was checked to exist)
DJ = "https://dev.java/learn/"
TUT = "https://docs.oracle.com/javase/tutorial/"
API = "https://docs.oracle.com/en/java/javase/21/docs/api/java.base/"
API25 = "https://docs.oracle.com/en/java/javase/25/docs/api/java.base/"
def r(title, url): return {"title": title, "url": url}
def jep(n, title): return r(f"JEP {n}: {title}", f"https://openjdk.org/jeps/{n}")

# ═════════════════════════════ BASIC (free for guests) ═════════════════════════════

page("Hello, World!", "Java 1.0 (1996)",
 "Every Java program starts in a class with a main method. javac compiles your code to bytecode; the JVM runs it anywhere.",
 ["Hello.java", "javac", "Hello.class", "JVM", "Output"],
 """
public class Hello {
    public static void main(String[] args) {
        System.out.println("Hello, World!");
        System.out.println("Welcome to Java 🚀");
    }
}
""", """
$ javac Hello.java
$ java Hello
Hello, World!
Welcome to Java 🚀
""", level="basic", refs=[
    r("dev.java: Your first Java code", DJ + "first-steps/first-java-code/"),
])

page("Variables & Data Types", "Java 1.0",
 "A variable is a labelled box. Primitives (int, double, boolean, char) hold values; String holds text.",
 ["Declare", "Assign", "Use"],
 """
public class Types {
    public static void main(String[] args) {
        int age = 21;
        double price = 99.5;
        boolean isJavaFun = true;
        char grade = 'A';
        String name = "Ajay";

        System.out.println(name + " is " + age);
        System.out.println("Price: " + price);
        System.out.println("Fun? " + isJavaFun + ", Grade: " + grade);
    }
}
""", """
$ java Types
Ajay is 21
Price: 99.5
Fun? true, Grade: A
""", level="basic", refs=[
    r("dev.java: Creating Variables", DJ + "language/constructs/basics/variables/"),
    r("dev.java: Primitive Types", DJ + "language/constructs/basics/primitive-types/"),
])

page("Operators", "Java 1.0",
 "Arithmetic (+ - * / %), comparison (== != > <) and logical (&& || !) operators combine values.",
 ["Values", "Operator", "Result"],
 """
public class Ops {
    public static void main(String[] args) {
        int a = 17, b = 5;
        System.out.println("a + b = " + (a + b));
        System.out.println("a / b = " + (a / b));   // integer division
        System.out.println("a % b = " + (a % b));   // remainder
        System.out.println("a > b ? " + (a > b));
        System.out.println("both even? " + (a % 2 == 0 && b % 2 == 0));
    }
}
""", """
a + b = 22
a / b = 3
a % b = 2
a > b ? true
both even? false
""", level="basic", refs=[
    r("dev.java: Using Operators", DJ + "language/constructs/basics/using-operators/"),
])

page("If / Else", "Java 1.0",
 "Branching: the program takes one path depending on a true/false condition.",
 ["Condition?", "true → block A", "false → block B"],
 """
public class Marks {
    public static void main(String[] args) {
        int marks = 72;
        if (marks >= 90) {
            System.out.println("Grade A+ 🏆");
        } else if (marks >= 60) {
            System.out.println("Grade B 👍");
        } else {
            System.out.println("Keep practising 💪");
        }
    }
}
""", """
Grade B 👍
""", level="basic", refs=[
    r("dev.java: Control Flow Statements", DJ + "language/constructs/basics/controlling-flow/"),
])

page("Switch Expressions", "Java 14 (2020)",
 "switch picks one branch by value. The modern arrow form returns a value directly — no break, no fall-through bugs.",
 ["day", "case → value", "result"],
 """
public class Fourteen {
    public static void main(String[] args) {
        String day = "SAT";
        String type = switch (day) {
            case "SAT", "SUN" -> "Weekend 🎉";
            case "MON" -> "Ugh, Monday 😴";
            default -> "Weekday 💼";
        };
        System.out.println(day + " is " + type);
    }
}
""", """
SAT is Weekend 🎉
""", level="basic", refs=[
    r("dev.java: Switch Expressions", DJ + "language/constructs/basics/switch-expression/"),
    jep(361, "Switch Expressions"),
])

page("Loops: for & while", "Java 1.0",
 "Loops repeat work. for = known count, while = repeat until a condition turns false.",
 ["Start", "Check", "Run body", "Update", "↺ Check"],
 """
public class Loops {
    public static void main(String[] args) {
        for (int i = 1; i <= 5; i++) {
            System.out.println("*".repeat(i));
        }
        int countdown = 3;
        while (countdown > 0) {
            System.out.println("T-minus " + countdown--);
        }
        System.out.println("Lift off! 🚀");
    }
}
""", """
*
**
***
****
*****
T-minus 3
T-minus 2
T-minus 1
Lift off! 🚀
""", level="basic", refs=[
    r("dev.java: Control Flow Statements", DJ + "language/constructs/basics/controlling-flow/"),
])

page("Arrays", "Java 1.0",
 "An array is a fixed-size row of boxes, indexed from 0.",
 ["[0] 10", "[1] 20", "[2] 30", "[3] 40"],
 """
public class Arrays1 {
    public static void main(String[] args) {
        int[] scores = {10, 20, 30, 40};
        int sum = 0;
        for (int i = 0; i < scores.length; i++) {
            System.out.println("scores[" + i + "] = " + scores[i]);
            sum += scores[i];
        }
        System.out.println("Total = " + sum);
    }
}
""", """
scores[0] = 10
scores[1] = 20
scores[2] = 30
scores[3] = 40
Total = 100
""", level="basic", refs=[
    r("dev.java: Creating Arrays", DJ + "language/constructs/basics/arrays/"),
])

page("Strings, StringBuilder & equals()", "Java 1.0",
 "A String never changes once made. == asks \"same object?\" while equals() asks \"same text?\" — always compare text with equals(). To build text step by step, use a StringBuilder.",
 ["\"java\" (pool)", "== same object?", "equals() same text?", "StringBuilder"],
 """
public class Strings {
    public static void main(String[] args) {
        String a = "java";
        String b = "java";             // reuses pooled "java"
        String c = new String("java"); // a brand-new object

        System.out.println(a == b);       // same object
        System.out.println(a == c);       // different object
        System.out.println(a.equals(c));  // same text ✅

        System.out.println(a.toUpperCase() + " " + a.length());
        System.out.println(a.charAt(0) + " " + a.indexOf("va"));

        StringBuilder sb = new StringBuilder();
        for (int i = 1; i <= 3; i++) {
            sb.append(i).append('-');
        }
        sb.setLength(sb.length() - 1);    // drop last '-'
        System.out.println(sb);
        System.out.println(sb.reverse());
    }
}
""", """
$ java Strings
true
false
true
JAVA 4
j 2
1-2-3
3-2-1
""", level="basic", refs=[
    r("dev.java: Strings", DJ + "language/constructs/numbers-strings/strings/"),
    r("dev.java: String Builders", DJ + "language/constructs/numbers-strings/string-builders/"),
])

page("Methods", "Java 1.0",
 "A method is a named, reusable block: input → work → output.",
 ["Input (args)", "Method body", "return value"],
 """
public class MathFun {
    static int square(int n) {
        return n * n;
    }
    static String greet(String name) {
        return "Hi, " + name + "!";
    }
    public static void main(String[] args) {
        System.out.println(square(7));
        System.out.println(greet("Coder"));
    }
}
""", """
49
Hi, Coder!
""", level="basic", refs=[
    r("dev.java: Defining Methods", DJ + "language/oop/classes-objects/defining-methods/"),
])

page("Classes & Objects", "Java 1.0",
 "A class is a blueprint; objects are things built from it, each with its own state.",
 ["class Car", "new Car()", "object in memory"],
 """
class Car {
    String model;
    int speed;

    Car(String model) { this.model = model; }

    void accelerate(int by) {
        speed += by;
        System.out.println(model + " → " + speed + " km/h");
    }
}

public class Garage {
    public static void main(String[] args) {
        Car c1 = new Car("Red car");
        Car c2 = new Car("Blue car");
        c1.accelerate(50);
        c2.accelerate(30);
        c1.accelerate(20);
    }
}
""", """
Red car → 50 km/h
Blue car → 30 km/h
Red car → 70 km/h
""", level="basic", refs=[
    r("dev.java: Creating Classes", DJ + "language/oop/classes-objects/creating-classes/"),
    r("dev.java: Creating and Using Objects", DJ + "language/oop/classes-objects/creating-objects/"),
])

page("static & final", "Java 1.0",
 "static means \"belongs to the class\": one copy shared by every object, used without new. final means \"assign once\": the value can never be changed afterwards.",
 ["class Student", "static count (shared)", "final name (fixed)", "Student.count"],
 """
class Student {
    static int count = 0;          // one copy for all
    static final String SCHOOL = "LearnVerse";
    final String name;             // set once

    Student(String name) {
        this.name = name;
        count++;
    }
    static String school() { return SCHOOL; }
}

public class StaticFinal {
    public static void main(String[] args) {
        new Student("Ravi");
        Student s = new Student("Neha");
        System.out.println("Students: " + Student.count);
        System.out.println(s.name + " @ " + Student.school());
        // s.name = "X";   // ❌ compile error: final
        final int max = 3;
        // max++;          // ❌ compile error: final
        System.out.println("max = " + max);
    }
}
""", """
$ java StaticFinal
Students: 2
Neha @ LearnVerse
max = 3
""", level="basic", refs=[
    r("Oracle tutorial: Class Members (static)", TUT + "java/javaOO/classvars.html"),
    r("dev.java: More on Classes", DJ + "language/oop/classes-objects/more-on-classes/"),
])

page("Encapsulation: private, getters & setters", "Java 1.0",
 "Keep fields private so nobody can put an object into a bad state. Outside code goes through public methods (getters/setters) that can check every change.",
 ["private balance", "deposit(amt)", "validate", "getBalance()"],
 """
class BankAccount {
    private String owner;
    private double balance;        // hidden from outside

    public String getOwner() { return owner; }
    public void setOwner(String owner) {
        if (owner == null || owner.isBlank()) {
            System.out.println("Owner can't be empty");
            return;
        }
        this.owner = owner;
    }

    public double getBalance() { return balance; }
    public void deposit(double amt) {
        if (amt <= 0) {
            System.out.println("Rejected: " + amt);
            return;
        }
        balance += amt;
    }
}

public class Bank {
    public static void main(String[] args) {
        BankAccount acc = new BankAccount();
        acc.setOwner("Ajay");
        acc.setOwner("  ");
        acc.deposit(500);
        acc.deposit(-200);
        // acc.balance = 1e9;   // ❌ private
        System.out.println(acc.getOwner() + ": " + acc.getBalance());
    }
}
""", """
$ java Bank
Owner can't be empty
Rejected: -200.0
Ajay: 500.0
""", level="basic", refs=[
    r("Oracle tutorial: Controlling Access", TUT + "java/javaOO/accesscontrol.html"),
    r("dev.java: Creating Classes", DJ + "language/oop/classes-objects/creating-classes/"),
])

page("Inheritance & Polymorphism", "Java 1.0",
 "A child class extends a parent and can override its behaviour. One call, many forms.",
 ["Animal", "Dog extends", "Cat extends", "speak() differs"],
 """
class Animal {
    void speak() { System.out.println("..."); }
}
class Dog extends Animal {
    @Override void speak() { System.out.println("Woof 🐶"); }
}
class Cat extends Animal {
    @Override void speak() { System.out.println("Meow 🐱"); }
}

public class Zoo {
    public static void main(String[] args) {
        Animal[] zoo = { new Dog(), new Cat(), new Animal() };
        for (Animal a : zoo) a.speak();
    }
}
""", """
Woof 🐶
Meow 🐱
...
""", level="basic", refs=[
    r("dev.java: Inheritance", DJ + "language/oop/inheritance/"),
])

page("Interfaces & Abstract Classes", "Java 1.0",
 "An interface is a contract: any class that implements it promises those methods. An abstract class can share real code with its children but can't be created on its own.",
 ["interface Shape", "abstract Base", "Circle extends", "Square extends"],
 """
interface Shape {
    double area();
}

abstract class Base implements Shape {
    abstract String name();
    void print() {             // shared code
        System.out.printf("%s area = %.2f%n",
                          name(), area());
    }
}

class Circle extends Base {
    double r = 1;
    String name() { return "Circle"; }
    public double area() { return Math.PI * r * r; }
}

class Square extends Base {
    double s = 3;
    String name() { return "Square"; }
    public double area() { return s * s; }
}

public class Shapes {
    public static void main(String[] args) {
        Base[] shapes = { new Circle(), new Square() };
        for (Base b : shapes) b.print();
        // new Base();  // ❌ abstract
    }
}
""", """
Circle area = 3.14
Square area = 9.00
""", level="basic", refs=[
    r("dev.java: Interfaces", DJ + "language/oop/interfaces/"),
    r("Oracle tutorial: Abstract Methods and Classes", TUT + "java/IandI/abstract.html"),
])

page("Enums", "Java 5",
 "An enum is a fixed set of named constants, and can carry data and methods.",
 ["RED", "YELLOW", "GREEN"],
 """
enum Signal {
    RED("Stop ✋"), YELLOW("Wait ⏳"), GREEN("Go 🚗");
    final String action;
    Signal(String action) { this.action = action; }
}

public class Traffic {
    public static void main(String[] args) {
        for (Signal s : Signal.values())
            System.out.println(s + " → " + s.action);
    }
}
""", """
RED → Stop ✋
YELLOW → Wait ⏳
GREEN → Go 🚗
""", level="basic", refs=[
    r("dev.java: Enums", DJ + "language/oop/classes-objects/enums/"),
])

page("Exceptions", "Java 1.0",
 "Errors become exception objects. try runs risky code, catch handles it, finally always runs.",
 ["try", "💥 throw", "catch", "finally"],
 """
public class Safe {
    public static void main(String[] args) {
        try {
            int[] box = new int[2];
            box[5] = 10;
        } catch (ArrayIndexOutOfBoundsException e) {
            System.out.println("Caught: " + e.getMessage());
        } finally {
            System.out.println("Cleanup done ✅");
        }
    }
}
""", """
Caught: Index 5 out of bounds for length 2
Cleanup done ✅
""", level="basic", refs=[
    r("dev.java: What Is an Exception?", DJ + "language/annotations-exceptions/exceptions/what-is-an-exception/"),
    r("dev.java: Catching and Handling Exceptions", DJ + "language/annotations-exceptions/exceptions/catching-handling/"),
])

page("Collections: List & Map", "Java 1.2 (1998)",
 "The Collections Framework gives growable lists, key→value maps and unique sets.",
 ["List: ordered", "Set: unique", "Map: key → value"],
 """
import java.util.*;

public class Coll {
    public static void main(String[] args) {
        List<String> langs = new ArrayList<>();
        langs.add("Java"); langs.add("SQL"); langs.add("React");

        Map<String, Integer> stars = new HashMap<>();
        stars.put("Java", 5);
        stars.put("SQL", 4);

        System.out.println(langs);
        System.out.println("Java stars: " + stars.get("Java"));
        System.out.println("Has React? " + langs.contains("React"));
    }
}
""", """
[Java, SQL, React]
Java stars: 5
Has React? true
""", level="basic", refs=[
    r("dev.java: The Collections Framework", DJ + "api/collections-and-streams/collections-framework/"),
])

page("Enhanced for, Autoboxing & Varargs", "Java 5",
 "for-each walks any collection; int ↔ Integer convert automatically; ... accepts any number of args.",
 ["int 5", "autobox", "Integer 5"],
 """
import java.util.List;

public class Five {
    static int sum(int... nums) {
        int total = 0;
        for (int n : nums) total += n;
        return total;
    }
    public static void main(String[] args) {
        List<Integer> list = List.of(1, 2, 3);   // autoboxed
        for (int n : list) System.out.print(n + " ");
        System.out.println();
        System.out.println("sum = " + sum(4, 5, 6, 7));
    }
}
""", """
1 2 3
sum = 22
""", level="basic", refs=[
    r("dev.java: Autoboxing and Unboxing", DJ + "language/constructs/numbers-strings/autoboxing/"),
])

# ═══════════════════════════ ADVANCED (logged-in users) ═══════════════════════════

page("Generics", "Java 5 (2004)",
 "Generics let a class work with any type while staying type-safe: Box<T>.",
 ["Box<T>", "Box<String>", "Box<Integer>"],
 """
class Box<T> {
    private T value;
    Box(T value) { this.value = value; }
    T get() { return value; }
}

public class Gen {
    public static void main(String[] args) {
        Box<String> word = new Box<>("Hello");
        Box<Integer> num = new Box<>(42);
        System.out.println(word.get().toUpperCase());
        System.out.println(num.get() + 8);
    }
}
""", """
HELLO
50
""", level="advanced", refs=[
    r("dev.java: Generics", DJ + "language/fp/generics/"),
    r("Oracle tutorial: Generics", TUT + "java/generics/index.html"),
])

page("Try-with-resources & Diamond <>", "Java 7 (2011)",
 "Resources declared in try(...) close automatically. The diamond <> infers generic types.",
 ["open", "use", "auto close()"],
 """
import java.util.*;

class Door implements AutoCloseable {
    Door() { System.out.println("Door opened 🚪"); }
    public void close() { System.out.println("Door closed 🔒"); }
}

public class Seven {
    public static void main(String[] args) {
        Map<String, List<Integer>> map = new HashMap<>(); // diamond
        try (Door d = new Door()) {
            System.out.println("Walking through...");
        }
        System.out.println("Strings in switch: " + switchOn("java"));
    }
    static String switchOn(String s) {
        switch (s) { case "java": return "☕"; default: return "?"; }
    }
}
""", """
Door opened 🚪
Walking through...
Door closed 🔒
Strings in switch: ☕
""", level="advanced", refs=[
    r("Oracle tutorial: try-with-resources", TUT + "essential/exceptions/tryResourceClose.html"),
    r("API: AutoCloseable", API + "java/lang/AutoCloseable.html"),
])

page("var — Local Type Inference", "Java 10 (2018)",
 "var lets the compiler figure out the type of a local variable from its value.",
 ["var x = 10", "compiler infers", "int x"],
 """
import java.util.*;

public class Ten {
    public static void main(String[] args) {
        var message = "Type inferred!";       // String
        var count = 3;                        // int
        var scores = new HashMap<String, Integer>();
        scores.put("quiz", 9);
        for (var entry : scores.entrySet())
            System.out.println(entry.getKey() + " = " + entry.getValue());
        System.out.println(message + " x" + count);
    }
}
""", """
quiz = 9
Type inferred! x3
""", level="advanced", refs=[
    r("dev.java: Using the var Type Identifier", DJ + "language/constructs/basics/using-var/"),
    jep(286, "Local-Variable Type Inference"),
])

page("Factory Methods & JShell", "Java 9 (2017)",
 "List.of / Set.of / Map.of build immutable collections in one line. JShell lets you try Java interactively.",
 ["List.of(...)", "immutable", "add() ❌"],
 """
import java.util.*;

public class Nine {
    public static void main(String[] args) {
        List<String> days = List.of("Mon", "Tue", "Wed");
        Map<String, Integer> age = Map.of("Ravi", 20, "Neha", 22);
        System.out.println(days);
        System.out.println(age.get("Neha"));
        try {
            days.add("Thu");
        } catch (UnsupportedOperationException e) {
            System.out.println("Immutable! can't add ❌");
        }
    }
}
""", """
[Mon, Tue, Wed]
22
Immutable! can't add ❌

$ jshell
jshell> 2 + 3
$1 ==> 5
""", level="advanced", refs=[
    r("dev.java: JShell", DJ + "first-steps/first-java-code/jshell-tool/"),
    jep(269, "Convenience Factory Methods for Collections"),
])

page("New String Methods", "Java 11 (2018, LTS)",
 "Java 11 added handy String helpers: isBlank, strip, repeat, lines. You can also run a single file directly: java File.java.",
 ["\"  hi  \"", "strip()", "\"hi\""],
 """
public class Eleven {
    public static void main(String[] args) {
        String s = "   Java   ";
        System.out.println("[" + s.strip() + "]");
        System.out.println("   ".isBlank());
        System.out.println("ha".repeat(3));
        "line1\\nline2\\nline3".lines()
            .map(l -> "→ " + l)
            .forEach(System.out::println);
    }
}
""", """
$ java Eleven.java      # no javac needed!
[Java]
true
hahaha
→ line1
→ line2
→ line3
""", level="advanced", refs=[
    r("dev.java: Launching Source-Code Programs", DJ + "first-steps/first-java-code/launch-simple-source-code-programs/"),
    r("API: String", API + "java/lang/String.html"),
])

page("Text Blocks", "Java 15 (2020)",
 "Triple quotes \"\"\" create multi-line strings — perfect for JSON, SQL and HTML.",
 ["\"\"\"", "multi-line text", "\"\"\""],
 '''
public class Fifteen {
    public static void main(String[] args) {
        String json = """
            {
              "name": "Ajay",
              "learning": "Java"
            }
            """;
        System.out.print(json);
    }
}
''', """
{
  "name": "Ajay",
  "learning": "Java"
}
""", level="advanced", refs=[
    r("Programmer's Guide to Text Blocks", "https://openjdk.org/projects/amber/guides/text-blocks-guide"),
    jep(378, "Text Blocks"),
])

page("Records", "Java 16 (2021)",
 "A record is a one-line data class: constructor, getters, equals, hashCode and toString for free.",
 ["record Point(x, y)", "auto getters", "auto toString"],
 """
public class Sixteen {
    record Point(int x, int y) {
        int distanceSq() { return x * x + y * y; }
    }
    public static void main(String[] args) {
        Point p = new Point(3, 4);
        System.out.println(p);
        System.out.println("x = " + p.x());
        System.out.println("d² = " + p.distanceSq());
        System.out.println(p.equals(new Point(3, 4)));

        Object o = "pattern";
        if (o instanceof String str)       // pattern matching instanceof
            System.out.println(str.length());
    }
}
""", """
Point[x=3, y=4]
x = 3
d² = 25
true
7
""", level="advanced", refs=[
    r("dev.java: Using Records", DJ + "language/oop/records/"),
    jep(395, "Records"),
])

page("Interface default & static Methods", "Java 8 (2014)",
 "Since Java 8 an interface can carry real code. A default method gives every implementer a ready-made behaviour (which it may override); a static method is a helper called on the interface itself.",
 ["interface Greeter", "default greet()", "override + super", "static of()"],
 """
interface Greeter {
    String name();                 // abstract

    default String greet() {       // has a body
        return "Hello, " + name() + "!";
    }

    static Greeter of(String n) {  // helper
        return () -> n;
    }
}

class Robot implements Greeter {
    public String name() { return "R2"; }

    @Override
    public String greet() {        // reuse default
        return "Beep. " + Greeter.super.greet();
    }
}

public class Defaults {
    public static void main(String[] args) {
        System.out.println(Greeter.of("Ajay").greet());
        System.out.println(new Robot().greet());
    }
}
""", """
$ java Defaults
Hello, Ajay!
Beep. Hello, R2!
""", level="advanced", refs=[
    r("Oracle tutorial: Default Methods", TUT + "java/IandI/defaultmethods.html"),
    r("dev.java: Interfaces", DJ + "language/oop/interfaces/"),
])

page("Lambdas", "Java 8 (2014)",
 "A lambda is a tiny anonymous function you can pass around: (x) -> x * 2.",
 ["(params)", "->", "expression"],
 """
import java.util.*;
import java.util.function.*;

public class Lambdas {
    public static void main(String[] args) {
        Function<Integer, Integer> doubleIt = x -> x * 2;
        BiFunction<Integer, Integer, Integer> add = (a, b) -> a + b;
        System.out.println(doubleIt.apply(21));
        System.out.println(add.apply(3, 4));

        List<String> names = new ArrayList<>(List.of("Zara", "Amit", "Ravi"));
        names.sort((a, b) -> a.compareTo(b));
        names.forEach(n -> System.out.println("👋 " + n));
    }
}
""", """
42
7
👋 Amit
👋 Ravi
👋 Zara
""", level="advanced", refs=[
    r("dev.java: Your First Lambda Expression", DJ + "language/fp/lambdas/first-lambdas/"),
])

page("Functional Interfaces & Composition", "Java 8",
 "Function, Predicate, Supplier and Consumer are ready-made one-method interfaces that lambdas fit into. Small functions snap together: andThen runs left→right, compose runs right→left, and/or/negate combine tests.",
 ["add2", "andThen times3", "(4+2)*3 = 18"],
 """
import java.util.function.*;

public class Compose {
    public static void main(String[] args) {
        Function<Integer, Integer> add2 = x -> x + 2;
        Function<Integer, Integer> times3 = x -> x * 3;

        // (4 + 2) * 3
        System.out.println(add2.andThen(times3).apply(4));
        // (4 * 3) + 2
        System.out.println(add2.compose(times3).apply(4));

        Predicate<String> notEmpty = s -> !s.isEmpty();
        Predicate<String> isShort = s -> s.length() < 5;
        Predicate<String> ok = notEmpty.and(isShort);
        System.out.println(ok.test("Java") + " "
            + ok.test("Kotlin") + " " + ok.test(""));
        System.out.println(ok.negate().test("Kotlin"));

        Supplier<String> hi = () -> "hi";
        UnaryOperator<String> twice = s -> s + s;
        Consumer<String> shout =
            s -> System.out.println(s.toUpperCase());
        shout.accept(twice.apply(hi.get()));
    }
}
""", """
$ java Compose
18
14
true false false
true
HIHI
""", level="advanced", refs=[
    r("dev.java: Using Lambdas (functional interfaces)", DJ + "language/fp/lambdas/functional-interfaces/"),
    r("dev.java: Combining Lambda Expressions", DJ + "language/fp/lambdas/combining-chaining-composing/"),
    r("API: java.util.function", API + "java/util/function/package-summary.html"),
])

page("Streams API", "Java 8",
 "Streams process data like a pipeline: source → filter → map → collect.",
 ["source", "filter", "map", "collect"],
 """
import java.util.*;
import java.util.stream.*;

public class Streams {
    public static void main(String[] args) {
        List<Integer> nums = List.of(1, 2, 3, 4, 5, 6, 7, 8);
        List<Integer> evenSquares = nums.stream()
            .filter(n -> n % 2 == 0)
            .map(n -> n * n)
            .collect(Collectors.toList());
        System.out.println(evenSquares);

        int total = nums.stream().mapToInt(Integer::intValue).sum();
        System.out.println("sum = " + total);
    }
}
""", """
[4, 16, 36, 64]
sum = 36
""", level="advanced", refs=[
    r("dev.java: Processing Data with Streams", DJ + "api/collections-and-streams/streams/map-filter-reduce/"),
    r("API: Stream", API + "java/util/stream/Stream.html"),
])

page("Comparator Chaining", "Java 8",
 "Build a sort order out of small pieces: comparing a key, then reversed(), then thenComparing() as a tie-breaker. No hand-written compare logic needed.",
 ["comparingInt(marks)", "reversed()", "thenComparing(name)", "sorted list"],
 """
import java.util.*;

public class Ranking {
    record Student(String name, int marks, int age) {}

    public static void main(String[] args) {
        List<Student> list = new ArrayList<>(List.of(
            new Student("Ravi", 85, 21),
            new Student("Neha", 92, 20),
            new Student("Amit", 85, 19),
            new Student("Zara", 92, 22)));

        // highest marks first, ties by name A→Z
        list.sort(Comparator
            .comparingInt(Student::marks).reversed()
            .thenComparing(Student::name));
        for (Student s : list)
            System.out.println(s.name() + " " + s.marks());

        Student youngest = Collections.min(list,
            Comparator.comparingInt(Student::age));
        System.out.println("Youngest: " + youngest.name());
    }
}
""", """
$ java Ranking
Neha 92
Zara 92
Amit 85
Ravi 85
Youngest: Amit
""", level="advanced", refs=[
    r("dev.java: Writing and Combining Comparators", DJ + "language/fp/lambdas/writing-comparators/"),
    r("API: Comparator", API + "java/util/Comparator.html"),
])

page("Collectors: groupingBy & partitioningBy", "Java 8",
 "Collectors turn a stream into a summary. groupingBy splits items into buckets by a key; partitioningBy splits them into exactly two buckets (true/false). A second collector decides what each bucket holds.",
 ["employees", "groupingBy(dept)", "counting / averaging", "Map result"],
 """
import java.util.*;
import static java.util.stream.Collectors.*;

public class Grouping {
    record Emp(String name, String dept, int pay) {}

    public static void main(String[] args) {
        var emps = List.of(
            new Emp("Asha", "Dev", 90),
            new Emp("Ravi", "QA", 60),
            new Emp("Neha", "Dev", 80),
            new Emp("Om", "QA", 70),
            new Emp("Zoya", "HR", 50));

        // TreeMap keeps the keys sorted
        Map<String, List<String>> names = emps.stream()
            .collect(groupingBy(Emp::dept, TreeMap::new,
                mapping(Emp::name, toList())));
        System.out.println(names);

        Map<String, Long> count = emps.stream()
            .collect(groupingBy(Emp::dept, TreeMap::new,
                counting()));
        System.out.println(count);

        Map<String, Double> avg = emps.stream()
            .collect(groupingBy(Emp::dept, TreeMap::new,
                averagingInt(Emp::pay)));
        System.out.println(avg);

        Map<Boolean, List<String>> high = emps.stream()
            .collect(partitioningBy(e -> e.pay() >= 70,
                mapping(Emp::name, toList())));
        System.out.println(high);
    }
}
""", """
$ java Grouping
{Dev=[Asha, Neha], HR=[Zoya], QA=[Ravi, Om]}
{Dev=2, HR=1, QA=2}
{Dev=85.0, HR=50.0, QA=65.0}
{false=[Ravi, Zoya], true=[Asha, Neha, Om]}
""", level="advanced", refs=[
    r("dev.java: Using a Collector", DJ + "api/collections-and-streams/streams/using-collectors/"),
    r("API: Collectors", API + "java/util/stream/Collectors.html"),
])

page("Optional & Date/Time API", "Java 8",
 "Optional wraps a value that might be missing — no more surprise NullPointerException. java.time gives clean dates.",
 ["maybe value", "Optional", "orElse()"],
 """
import java.util.Optional;
import java.time.*;

public class Opt {
    public static void main(String[] args) {
        Optional<String> found = Optional.of("Ajay");
        Optional<String> missing = Optional.empty();
        System.out.println(found.map(String::toUpperCase).orElse("nobody"));
        System.out.println(missing.orElse("nobody"));

        LocalDate exam = LocalDate.of(2026, 12, 25);
        System.out.println("Exam day: " + exam.getDayOfWeek());
    }
}
""", """
AJAY
nobody
Exam day: FRIDAY
""", level="advanced", refs=[
    r("dev.java: Using Optionals", DJ + "api/collections-and-streams/streams/optionals/"),
    r("dev.java: Dates and Regular Expressions", DJ + "api/date-time-regex/"),
    r("API: Optional", API + "java/util/Optional.html"),
])

page("Custom Exceptions: Checked vs Unchecked", "Java 1.0",
 "Make your own exception types to name your errors. Extend Exception for a checked one — callers must catch or declare it (a problem they can plan for). Extend RuntimeException for an unchecked one — usually a bug, like a bad argument.",
 ["pay(amt)", "amt ≤ 0 → unchecked", "amt > balance → checked", "catch each"],
 """
// checked: the compiler forces callers to handle it
class NoFundsException extends Exception {
    NoFundsException(String msg) { super(msg); }
}
// unchecked: signals a programming mistake
class BadAmountException extends RuntimeException {
    BadAmountException(String msg) { super(msg); }
}

public class Wallet {
    static int balance = 100;

    static void pay(int amt) throws NoFundsException {
        if (amt <= 0)
            throw new BadAmountException("amount " + amt);
        if (amt > balance)
            throw new NoFundsException(
                "need " + amt + ", have " + balance);
        balance -= amt;
        System.out.println("Paid " + amt + ", left " + balance);
    }

    public static void main(String[] args) {
        for (int amt : new int[] {30, 500, -5}) {
            try {
                pay(amt);
            } catch (NoFundsException e) {
                System.out.println("Checked: " + e.getMessage());
            } catch (BadAmountException e) {
                System.out.println("Unchecked: " + e.getMessage());
            }
        }
    }
}
""", """
$ java Wallet
Paid 30, left 70
Checked: need 500, have 70
Unchecked: amount -5
""", level="advanced", refs=[
    r("dev.java: Throwing Exceptions", DJ + "language/annotations-exceptions/exceptions/throwing/"),
    r("dev.java: Unchecked Exceptions", DJ + "language/annotations-exceptions/exceptions/unchecked-exception-controversy/"),
])

page("Sequenced Collections", "Java 21",
 "Ordered collections now share getFirst, getLast and reversed.",
 ["first", "...", "last"],
 """
import java.util.*;

public class Seq {
    public static void main(String[] args) {
        List<String> queue = new ArrayList<>(List.of("A", "B", "C", "D"));
        System.out.println(queue.getFirst());
        System.out.println(queue.getLast());
        System.out.println(queue.reversed());
        queue.addFirst("Start");
        System.out.println(queue);
    }
}
""", """
A
D
[D, C, B, A]
[Start, A, B, C, D]
""", level="advanced", refs=[
    jep(431, "Sequenced Collections"),
    r("API: SequencedCollection", API + "java/util/SequencedCollection.html"),
])

page("ExecutorService & Future", "Java 5",
 "Instead of creating threads by hand, hand tasks to a thread pool. submit() returns a Future — a receipt you later trade in with get() for the task's result. Always shut the pool down when done.",
 ["submit(task)", "pool of 3 threads", "Future", "get() result"],
 """
import java.util.*;
import java.util.concurrent.*;

public class Pool {
    public static void main(String[] args) throws Exception {
        ExecutorService pool = Executors.newFixedThreadPool(3);

        List<Future<Integer>> futures = new ArrayList<>();
        for (int n = 1; n <= 5; n++) {
            int x = n;
            futures.add(pool.submit(() -> x * x));
        }

        int sum = 0;
        for (int i = 0; i < futures.size(); i++) {
            int v = futures.get(i).get();   // waits if needed
            System.out.println("task " + (i + 1) + " -> " + v);
            sum += v;
        }
        System.out.println("sum = " + sum);

        pool.shutdown();
        boolean done = pool.awaitTermination(1, TimeUnit.SECONDS);
        System.out.println("pool closed? " + done);
    }
}
""", """
$ java Pool
task 1 -> 1
task 2 -> 4
task 3 -> 9
task 4 -> 16
task 5 -> 25
sum = 55
pool closed? true
""", level="advanced", refs=[
    r("Oracle tutorial: Executors", TUT + "essential/concurrency/executors.html"),
    r("API: ExecutorService", API + "java/util/concurrent/ExecutorService.html"),
])

page("CompletableFuture", "Java 8",
 "A CompletableFuture is a result that will arrive later. Instead of blocking, you describe what happens next: thenApply transforms it, thenCombine joins two results, exceptionally recovers from a failure.",
 ["supplyAsync A", "supplyAsync B", "thenCombine", "thenApply", "join()"],
 """
import java.util.concurrent.CompletableFuture;

public class Async {
    static int price(String item) { return item.length() * 10; }
    static int callServer() {
        throw new IllegalStateException("server down");
    }

    public static void main(String[] args) {
        var book = CompletableFuture.supplyAsync(() -> price("book"));
        var pen  = CompletableFuture.supplyAsync(() -> price("pen"));

        String total = book
            .thenCombine(pen, Integer::sum)   // wait for both
            .thenApply(t -> "Total: Rs " + t)
            .join();
        System.out.println(total);

        String safe = CompletableFuture
            .supplyAsync(Async::callServer)
            .thenApply(x -> "Got " + x)       // skipped on error
            .exceptionally(ex ->
                "Recovered: " + ex.getCause().getMessage())
            .join();
        System.out.println(safe);
    }
}
""", """
$ java Async
Total: Rs 70
Recovered: server down
""", level="advanced", refs=[
    r("API: CompletableFuture", API + "java/util/concurrent/CompletableFuture.html"),
    r("Oracle tutorial: Concurrency", TUT + "essential/concurrency/index.html"),
])

# ═════════════════════════ EXPERT (approved premium users) ═════════════════════════

page("Generics Wildcards & PECS", "Java 5",
 "List<Integer> is NOT a List<Number>. Wildcards fix that: use ? extends T when you only read (the list Produces), and ? super T when you only write (the list Consumes). Memory trick: PECS — Producer Extends, Consumer Super.",
 ["List<? extends Number>", "read ✅ add ❌", "List<? super Integer>", "add ✅"],
 """
import java.util.*;

public class Pecs {
    // Producer Extends: we only READ numbers out
    static double sum(List<? extends Number> src) {
        double total = 0;
        for (Number n : src) total += n.doubleValue();
        return total;
    }

    // Consumer Super: we only PUT integers in
    static void fill(List<? super Integer> dst, int n) {
        for (int i = 1; i <= n; i++) dst.add(i);
    }

    static <T> void copy(List<? super T> dst,
                         List<? extends T> src) {
        for (T t : src) dst.add(t);
    }

    public static void main(String[] args) {
        List<Integer> ints = List.of(1, 2, 3);
        List<Double> dbls = List.of(1.5, 2.5);
        System.out.println(sum(ints) + " " + sum(dbls));

        List<Number> nums = new ArrayList<>();
        fill(nums, 3);
        copy(nums, dbls);
        System.out.println(nums);

        List<Object> objs = new ArrayList<>();
        copy(objs, List.of("a", "b"));
        System.out.println(objs);
        // List<Number> bad = ints;  // ❌ won't compile
    }
}
""", """
$ java Pecs
6.0 4.0
[1, 2, 3, 1.5, 2.5]
[a, b]
""", level="expert", refs=[
    r("Oracle tutorial: Wildcards", TUT + "java/generics/wildcards.html"),
    r("dev.java: Generics", DJ + "language/fp/generics/"),
])

page("Builder Pattern & Immutability", "Design pattern",
 "An immutable object can't change after it is built, so it is safe to share between threads. A Builder collects many optional settings step by step, then build() creates the final object. Copy incoming lists so no outsider can change them later.",
 ["new Builder(size)", ".topping() ...", ".build()", "final, unmodifiable"],
 """
import java.util.*;

public final class Pizza {
    private final String size;
    private final List<String> toppings;
    private final boolean cheese;

    private Pizza(Builder b) {
        size = b.size;
        toppings = List.copyOf(b.toppings); // safe copy
        cheese = b.cheese;
    }
    public List<String> toppings() { return toppings; }
    @Override public String toString() {
        return size + " pizza " + toppings
            + (cheese ? " + extra cheese" : "");
    }

    public static class Builder {
        private final String size;
        private final List<String> toppings = new ArrayList<>();
        private boolean cheese;

        public Builder(String size) { this.size = size; }
        public Builder topping(String t) {
            toppings.add(t); return this;
        }
        public Builder extraCheese() {
            cheese = true; return this;
        }
        public Pizza build() { return new Pizza(this); }
    }

    public static void main(String[] args) {
        Pizza p = new Pizza.Builder("Large")
            .topping("paneer").topping("onion")
            .extraCheese()
            .build();
        System.out.println(p);
        try {
            p.toppings().add("pineapple");
        } catch (UnsupportedOperationException e) {
            System.out.println("Immutable: toppings are locked");
        }
    }
}
""", """
$ java Pizza
Large pizza [paneer, onion] + extra cheese
Immutable: toppings are locked
""", level="expert", refs=[
    r("Oracle tutorial: Immutable Objects", TUT + "essential/concurrency/imstrat.html"),
    r("API: List.copyOf", API + "java/util/List.html"),
])

page("Annotations & Reflection", "Java 5",
 "An annotation is a label you stick on code. With RUNTIME retention, a program can read those labels while running using reflection — inspecting classes and calling methods by name. This is how test runners and frameworks find your code.",
 ["@Test on methods", "getDeclaredMethods()", "isAnnotated?", "invoke()", "PASS / FAIL"],
 """
import java.lang.annotation.*;
import java.lang.reflect.*;
import java.util.*;

@Retention(RetentionPolicy.RUNTIME)
@Target(ElementType.METHOD)
@interface Check {
    String value() default "";
}

class CalcChecks {
    @Check("adds numbers")
    public void add() {
        if (2 + 2 != 4) throw new AssertionError();
    }
    @Check("divides numbers")
    public void divide() {
        int zero = 0;
        System.out.println(1 / zero);
    }
    public void helper() {}           // not a check
}

public class MiniRunner {
    public static void main(String[] args) throws Exception {
        Class<?> cls = CalcChecks.class;
        Object obj = cls.getDeclaredConstructor().newInstance();

        Method[] ms = cls.getDeclaredMethods();
        // reflection order is not fixed, so sort by name
        Arrays.sort(ms, Comparator.comparing(Method::getName));

        for (Method m : ms) {
            Check c = m.getAnnotation(Check.class);
            if (c == null) continue;
            try {
                m.invoke(obj);
                System.out.println("PASS " + m.getName()
                    + " (" + c.value() + ")");
            } catch (InvocationTargetException e) {
                System.out.println("FAIL " + m.getName()
                    + ": " + e.getCause());
            }
        }
    }
}
""", """
$ java MiniRunner
PASS add (adds numbers)
FAIL divide: java.lang.ArithmeticException: / by zero
""", level="expert", refs=[
    r("dev.java: Annotations", DJ + "language/annotations-exceptions/annotations/"),
    r("dev.java: Reflection and Method Handles", DJ + "api/reflection-method-handles/"),
    r("API: java.lang.reflect.Method", API + "java/lang/reflect/Method.html"),
])

page("Sealed Classes", "Java 17 (2021, LTS)",
 "sealed controls exactly which classes may extend a type — a closed family.",
 ["sealed Vehicle", "permits Car", "permits Bike"],
 """
sealed interface Vehicle permits Car, Bike {}
record Car(int seats) implements Vehicle {}
record Bike(boolean electric) implements Vehicle {}

public class Seventeen {
    static String describe(Vehicle v) {
        if (v instanceof Car c) return "Car with " + c.seats() + " seats";
        if (v instanceof Bike b) return b.electric() ? "E-Bike ⚡" : "Bike 🚲";
        return "?";
    }
    public static void main(String[] args) {
        System.out.println(describe(new Car(5)));
        System.out.println(describe(new Bike(true)));
    }
}
""", """
Car with 5 seats
E-Bike ⚡
""", level="expert", refs=[
    jep(409, "Sealed Classes"),
    r("dev.java: Inheritance", DJ + "language/oop/inheritance/"),
])

page("Pattern Matching for switch", "Java 21 (2023, LTS)",
 "switch can match on types and take records apart (record patterns), with guards using when.",
 ["object", "match type", "deconstruct", "result"],
 """
public class TwentyOne {
    sealed interface Shape permits Circle, Rect {}
    record Circle(double r) implements Shape {}
    record Rect(double w, double h) implements Shape {}

    static String info(Shape s) {
        return switch (s) {
            case Circle(double r) when r > 10 -> "Big circle";
            case Circle(double r) -> "Circle r=" + r;
            case Rect(double w, double h) -> "Rect area=" + (w * h);
        };
    }
    public static void main(String[] args) {
        System.out.println(info(new Circle(2)));
        System.out.println(info(new Circle(50)));
        System.out.println(info(new Rect(3, 4)));
    }
}
""", """
Circle r=2.0
Big circle
Rect area=12.0
""", level="expert", refs=[
    r("dev.java: Using Pattern Matching", DJ + "language/fp/pattern-matching/"),
    jep(441, "Pattern Matching for switch"),
    jep(440, "Record Patterns"),
])

page("Fork/Join: Parallel Sum", "Java 7 (2011)",
 "Fork/Join is divide and conquer on all CPU cores: if a job is small, do it; if it is big, split it in two, fork one half to another worker, compute the other half yourself, then join the results. Idle workers steal queued work.",
 ["sum 1..1,000,000", "split in halves", "fork() + compute()", "join()", "total"],
 """
import java.util.concurrent.*;
import java.util.stream.LongStream;

public class ForkSum extends RecursiveTask<Long> {
    static final int LIMIT = 10_000;
    final long[] arr;
    final int lo, hi;

    ForkSum(long[] arr, int lo, int hi) {
        this.arr = arr; this.lo = lo; this.hi = hi;
    }

    @Override
    protected Long compute() {
        if (hi - lo <= LIMIT) {          // small: just add
            long s = 0;
            for (int i = lo; i < hi; i++) s += arr[i];
            return s;
        }
        int mid = (lo + hi) >>> 1;       // big: split
        var left = new ForkSum(arr, lo, mid);
        var right = new ForkSum(arr, mid, hi);
        left.fork();                     // run in parallel
        return right.compute() + left.join();
    }

    public static void main(String[] args) {
        long[] nums = LongStream.rangeClosed(1, 1_000_000)
                                .toArray();
        long total = ForkJoinPool.commonPool()
            .invoke(new ForkSum(nums, 0, nums.length));
        System.out.println("fork/join sum = " + total);

        // parallel streams use the same pool under the hood
        long check = LongStream.of(nums).parallel().sum();
        System.out.println("stream check  = " + check);
    }
}
""", """
$ java ForkSum
fork/join sum = 500000500000
stream check  = 500000500000
""", level="expert", refs=[
    r("Oracle tutorial: Fork/Join", TUT + "essential/concurrency/forkjoin.html"),
    r("API: RecursiveTask", API + "java/util/concurrent/RecursiveTask.html"),
])

page("Virtual Threads", "Java 21 (2023, LTS)",
 "Virtual threads are ultra-light threads managed by the JVM — run thousands of blocking tasks cheaply. When one waits, the JVM parks it and reuses the OS thread for others.",
 ["10,000 tasks", "virtual threads", "few OS threads"],
 """
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Virtual {
    public static void main(String[] args) throws Exception {
        AtomicInteger done = new AtomicInteger();
        try (var exec = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 10_000; i++) {
                exec.submit(() -> {
                    Thread.sleep(100);    // blocking is cheap
                    return done.incrementAndGet();
                });
            }
        }   // close() waits for every task
        System.out.println("Tasks done: " + done.get());

        Thread t = Thread.ofVirtual().name("worker-1").start(() -> {
            Thread me = Thread.currentThread();
            System.out.println(me.getName()
                + " virtual? " + me.isVirtual());
        });
        t.join();
    }
}
""", """
$ java Virtual
Tasks done: 10000
worker-1 virtual? true
""", level="expert", refs=[
    r("dev.java: Virtual Threads", DJ + "api/virtual-threads/"),
    jep(444, "Virtual Threads"),
])

page("Stream Gatherers", "Java 24 (2025)",
 "Gatherers let you plug custom intermediate steps into a stream with .gather(...). Built-ins include windowFixed (chunks), windowSliding (overlapping windows) and scan (running totals) — things map/filter can't express.",
 ["stream", ".gather(...)", "windows / running state", "toList()"],
 """
import java.util.List;
import java.util.stream.Gatherers;

public class Gather {
    public static void main(String[] args) {
        var nums = List.of(1, 2, 3, 4, 5, 6, 7);

        // chunks of 3
        System.out.println(nums.stream()
            .gather(Gatherers.windowFixed(3))
            .toList());

        // overlapping pairs
        System.out.println(nums.stream()
            .gather(Gatherers.windowSliding(2))
            .toList());

        // running total
        System.out.println(nums.stream()
            .gather(Gatherers.scan(() -> 0, Integer::sum))
            .toList());

        // one final value
        System.out.println(nums.stream()
            .gather(Gatherers.fold(() -> "", (s, n) -> s + n))
            .toList());
    }
}
""", """
$ java Gather.java
[[1, 2, 3], [4, 5, 6], [7]]
[[1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 7]]
[1, 3, 6, 10, 15, 21, 28]
[1234567]
""", level="expert", refs=[
    r("dev.java: The Gatherer API", DJ + "api/collections-and-streams/streams/gatherers/"),
    jep(485, "Stream Gatherers"),
    r("API (Java 25): Gatherers", API25 + "java/util/stream/Gatherers.html"),
])

page("Scoped Values", "Java 25 (2025, LTS)",
 "A ScopedValue shares a read-only value with every method called inside a scope, without passing it as a parameter. It is a safer, cheaper ThreadLocal: it can't be changed, and it disappears automatically when the scope ends.",
 ["where(USER, \"Ajay\")", ".run(...)", "USER.get() anywhere inside", "scope ends → unbound"],
 """
public class Scoped {
    static final ScopedValue<String> USER =
        ScopedValue.newInstance();

    public static void main(String[] args) {
        System.out.println("bound? " + USER.isBound());

        ScopedValue.where(USER, "Ajay").run(Scoped::handle);
        ScopedValue.where(USER, "Neha").run(Scoped::handle);

        System.out.println("after: " + USER.orElse("guest"));
    }

    static void handle() {           // no parameter needed
        log("start");
        ScopedValue.where(USER, "admin")
                   .run(() -> log("nested"));
        log("end");
    }

    static void log(String msg) {
        System.out.println(USER.get() + ": " + msg);
    }
}
""", """
$ java Scoped.java
bound? false
Ajay: start
admin: nested
Ajay: end
Neha: start
admin: nested
Neha: end
after: guest
""", level="expert", refs=[
    jep(506, "Scoped Values"),
    r("API (Java 25): ScopedValue", API25 + "java/lang/ScopedValue.html"),
])

page("Compact Source Files", "Java 25 (2025, LTS)",
 "Beginners can now write a main method without a class, and print with IO.println. Unnamed variables (_) mark values you don't need.",
 ["void main()", "IO.println", "Output"],
 """
// Hello.java — no class, no static, no String[] args!
void main() {
    IO.println("Hello from Java 25 ✨");
    var langs = java.util.List.of("Java", "SQL", "React");
    for (var _ : langs) IO.print("⭐");
    IO.println("");
    IO.println("You finished the Java notebook! 🎓");
}
""", """
$ java Hello.java
Hello from Java 25 ✨
⭐⭐⭐
You finished the Java notebook! 🎓
""", level="expert", refs=[
    jep(512, "Compact Source Files and Instance Main Methods"),
])

BOOK = dict(slug="java", title="Java Notebook", subtitle="From Java 1.0 to Java 25",
            color="#f89820", accent="#5382a1", icon="☕", language="java", sortOrder=1, pages=P)
