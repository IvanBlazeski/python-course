import java.math.BigInteger;

public class NoOverflow {

    public static void main(String[] args) {
        // 1. 2^1000
        BigInteger number = BigInteger.TWO.pow(1000);

        int digitSum = 0;
        for (char ch : number.toString().toCharArray()) {
            digitSum += ch - '0';
        }

        // 2. 100!
        BigInteger factorial = BigInteger.ONE;
        for (int i = 1; i <= 100; i++) {
            factorial = factorial.multiply(BigInteger.valueOf(i));
        }

        int factDigitSum = 0;
        for (char ch : factorial.toString().toCharArray()) {
            factDigitSum += ch - '0';
        }

        System.out.println("Digit sum of 2^1000: " + digitSum);
        System.out.println("Digit sum of 100!:   " + factDigitSum);
    }
}