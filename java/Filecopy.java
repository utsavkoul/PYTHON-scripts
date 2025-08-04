import java.io.*;
public class Filecopy {
       public static void main(String[] args) throws IOException{
        

        FileReader inputx = null;
        FileWriter outputx = null;
        try{
            inputx = new FileReader("inputfile.txt");
            outputx = new FileWriter("outputfile1.txt"); 
            int charx;
            while ((charx = inputx.read()) != -1);{
            outputx.write(charx);
            }
        }
        finally {
            if (inputx != null){
                inputx.close();

            }
            if (outputx != null){
                outputx.close();
            }
        }
       }    
}
