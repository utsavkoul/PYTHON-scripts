public class Myoverloading{
   
    public static void main(string[] args) {
    int x = 50;
    int y = 34;
    double s = 14.3;
    double r = 13.6;
    int resultant1 = minfunc (x, y);
    double resultant2 = minfunc (s, r);
    System.out.println("value of minfunc=" + resultant1);
    
    System.out.println("value of minfunc= " + resultant2);
}
public static int minfunc(int num1, int num2) {
int minval;
if (num1 > num2)
minval = num2;
else
minval = num1;
return minval;
}
public static double minfunc(double num1, double num2) {
double minval;
if (num1 > num2)
minval = num2;
else
minval = num1;
return minval;
}
}