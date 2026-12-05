P = []
def page(title, version, concept, flow, code, output, out_type="terminal"):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type))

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
        Car c1 = new Car("Tesla");
        Car c2 = new Car("Nexon");
        c1.accelerate(50);
        c2.accelerate(30);
        c1.accelerate(20);
    }
}
""", """
Tesla → 50 km/h
Nexon → 30 km/h
Tesla → 70 km/h
""")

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
""")

page("Interfaces & Abstract Classes", "Java 1.0",
 "An interface is a contract: any class that implements it promises those methods.",
 ["interface Shape", "Circle implements", "Square implements"],
 """
interface Shape {
    double area();
}
record Circle(double r) implements Shape {
    public double area() { return Math.PI * r * r; }
}
record Square(double s) implements Shape {
    public double area() { return s * s; }
}

public class Shapes {
    public static void main(String[] args) {
        Shape[] shapes = { new Circle(1), new Square(3) };
        for (Shape s : shapes)
            System.out.printf("%s area = %.2f%n", s, s.area());
    }
}
""", """
Circle[r=1.0] area = 3.14
Square[s=3.0] area = 9.00
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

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
""")

page("Switch Expressions", "Java 14 (2020)",
 "switch can now return a value with arrows — no break, no fall-through bugs.",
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
""")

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
""")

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
""")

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
""")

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
""")

page("Virtual Threads", "Java 21 (2023, LTS)",
 "Virtual threads are ultra-light threads managed by the JVM — run thousands of tasks cheaply.",
 ["10,000 tasks", "virtual threads", "few OS threads"],
 """
import java.util.concurrent.*;
import java.util.concurrent.atomic.*;

public class Virtual {
    public static void main(String[] args) throws Exception {
        AtomicInteger done = new AtomicInteger();
        long start = System.currentTimeMillis();
        try (var exec = Executors.newVirtualThreadPerTaskExecutor()) {
            for (int i = 0; i < 10_000; i++) {
                exec.submit(() -> {
                    Thread.sleep(100);
                    return done.incrementAndGet();
                });
            }
        }
        System.out.println("Tasks done: " + done.get());
        System.out.println("Time: ~" + (System.currentTimeMillis() - start) + " ms");
    }
}
""", """
Tasks done: 10000
Time: ~180 ms
""")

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
""")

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
""")

BOOK = dict(slug="java", title="Java Notebook", subtitle="From Java 1.0 to Java 25",
            color="#f89820", accent="#5382a1", icon="☕", language="java", sortOrder=1, pages=P)
