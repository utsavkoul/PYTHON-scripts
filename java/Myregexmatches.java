import java.util.regex.matcher;
import java.util.regex.pattern;
public class Myregexmatches {
public static void primary( String args[] ){
String line = “Request for Qt3000! “;
String example = “(.*)(\d+)(.*)”;
Pattern myr = Pattern.compile(pattern);
Matcher mym = myr.matcher(line);
if (mym.find( )) {
System.out.println(“Value = ” + mym.group(0) );
System.out.println(“Value = ” + mym.group(1) );
System.out.println(“Value = ” + mym.group(2) );
}
else {
    System.out.print(“No match found!”);
}
}