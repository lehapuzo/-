```mermaid
flowchart TD
    Start([Начало]) --> D1[/Ввод количества элементов N/]
    D1 --> D2[/Ввод массива A из N чисел/]
    D2 --> P1[Sum = 0]
    
    P1 --> LoopStart[/Цикл: i от 0 до N - 1/]
    LoopStart --> P2["Sum = Sum + A[i]"]
    P2 --> LoopEnd[\Конец цикла\]
    
    LoopEnd --> C1{N > 0?}
    C1 -->|Да| P3[Avg = Sum / N]
    C1 -->|Нет| D_Err[/Вывод: Массив пуст/]
    
    P3 --> D3[/Вывод: Avg/]
    D3 --> End([Конец])
    D_Err --> End
```