# Program Flow Diagram - Prime Number Checker

## Flowchart

```mermaid
flowchart TD
    Start([Program Start]) --> Import[Import sys and math]
    Import --> MainCheck{__name__ == '__main__'?}
    MainCheck -->|Yes| Main[main function]
    MainCheck -->|No| End1([End])
    
    Main --> GetInput[get_valid_integer<br/>prompt user for input]
    GetInput --> Loop[While True Loop]
    Loop --> Input[Get user input.strip]
    Input --> CheckExit{input.lower == 'exit'?}
    CheckExit -->|Yes| Exit[Print 'Exiting...'<br/>Return None]
    CheckExit -->|No| Validate{Is valid integer?<br/>lstrip'-'.isdigit}
    Validate -->|No| Error[Print error message<br/>Continue loop]
    Validate -->|Yes| ReturnInt[Return int user_input]
    Error --> Loop
    Exit --> CheckNone{number is None?}
    ReturnInt --> CheckNone
    CheckNone -->|Yes| End2([Program Ends])
    CheckNone -->|No| PrimeCheck[Call is_prime number]
    
    PrimeCheck --> Prime1{n <= 1?}
    Prime1 -->|Yes| NotPrime1[Return False]
    Prime1 -->|No| Prime2{n <= 3?}
    Prime2 -->|Yes| IsPrime1[Return True]
    Prime2 -->|No| Prime3{n % 2 == 0 OR<br/>n % 3 == 0?}
    Prime3 -->|Yes| NotPrime2[Return False]
    Prime3 -->|No| CalcLimit[limit = math.isqrt n]
    CalcLimit --> LoopCheck[For i in range 5, limit+1, step 6]
    LoopCheck --> DivCheck{n % i == 0 OR<br/>n % i+2 == 0?}
    DivCheck -->|Yes| NotPrime3[Return False]
    DivCheck -->|No| NextIter{More iterations?}
    NextIter -->|Yes| LoopCheck
    NextIter -->|No| IsPrime2[Return True]
    
    NotPrime1 --> Result
    NotPrime2 --> Result
    NotPrime3 --> Result
    IsPrime1 --> Result
    IsPrime2 --> Result
    
    Result{is_prime returns?}
    Result -->|True| PrintPrime[Print 'Yes, that is prime.']
    Result -->|False| PrintNotPrime[Print 'No, that is not prime.']
    PrintPrime --> End3([Program Ends])
    PrintNotPrime --> End3
```

## Function Structure

```
Program Execution:
│
├── Imports (sys, math)
│
└── main()
    │
    ├── get_valid_integer()
    │   │
    │   ├── Input Loop:
    │   │   ├── Get user input
    │   │   ├── Check for 'exit' → Return None
    │   │   ├── Validate integer format
    │   │   └── Return integer or show error
    │   │
    │   └── Return: integer or None
    │
    ├── If number is None → Exit
    │
    └── is_prime(number)
        │
        ├── Quick checks:
        │   ├── n <= 1 → False
        │   ├── n <= 3 → True
        │   └── Divisible by 2 or 3 → False
        │
        ├── Advanced check:
        │   ├── Calculate sqrt limit
        │   ├── Check divisors (6k±1 pattern)
        │   │   └── i, i+2 from 5 to limit
        │   └── If divisible → False
        │
        └── Return: True (prime) or False (not prime)
            │
            └── Print result message
```

## Key Algorithms

### is_prime() - 6k±1 Optimization
- Checks numbers in the form 6k±1 (5, 7, 11, 13, 17, 19, ...)
- More efficient than checking all odd numbers
- Tests both i and i+2 in each iteration

### get_valid_integer() - Input Validation
- Continuous loop until valid input
- Accepts negative and positive integers
- Allows "exit" command to quit
- Shows error messages for invalid input
