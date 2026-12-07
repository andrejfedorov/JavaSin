public class main {

    private static final int max_count=10;
    private int counter;

    public void DoSomething(int Value){
        int x=1+2;
        if(x>0){
            System.out.println("hello, world" );
        }
        for(int i=0;i<max_count;i++){
            counter+=i;
        }
        String s = """
            text block with "quotes" and // slashes
            """;
        // this is a comment with if(x){
        /* this is a block comment
           with for(;;) and { } */
    }
    public int GetCounter( ){
        return counter ;
    }
}