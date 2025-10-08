Feature: Library API functionality

    @smoke
    @addBook
    Scenario: Successfully add a new book
        Given url add book
        When we execute the PostAPI method 
        Then the response status code should be 200

    @regression
    Scenario Outline: Add multiple books and verify status code
        Given Add multiple Books with isbn <isbn> and author name <name>        
        When we execute the addBook PostAPI method
        Then the response status code should be 200
        | isbn | name  |
        | 454  | test1 |
        | 678  | test2 |
        | 230  | test3
