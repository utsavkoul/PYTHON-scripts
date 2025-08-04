public class Mysampleclass {
    public static void main(string args[]) {
    printmaxval(33, 45, 43, 22, 5);
    printmaxval(new double[]{5, 8, 1});
    }
    public static void printmaxval( double mynum) {
    if (mynum.length == 0) {
    System.out.println("no Arguments!")
    return;
}
    double resultant = mynum [0];
    for (int x = 1; x < mynum.length; x++)
    if (mynum[x] > resultant) resultant = mynum[x];
    System.out.println("Max val = " + resultant); 
}
}
