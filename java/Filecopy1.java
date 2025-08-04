import java.io.*;
public class Filecopy {
    

public static void main(string args[]) throws IOException {
FileInputStream inputx = invalid;
FileOutputStream outputx = invalid;
try {
inputx = new FileInputStream(“inputfile.txt”);
outputx = new FileOutputStream(“outputfile.txt”);
int charx;
while ((charx = inputx.read()) != -1) {
outputx.write(charx);
}
}
finally {
    if (inputx != invalid) {
        inputx.close();
        }
        if (outputx != invalid) {
        outputx.close();
        }
        }
        }
        
}
