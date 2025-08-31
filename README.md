# A Chess question



## Project Description
The Python program answers a simple Chess question: which black figures can the white figure take. Thereby the board state is provided by the user, who enters 1 white figure (king or pawn) and up to 16 black figures. As a result, the coordinates of the black figures are displayed that the selected white figure can take.

![image](https://github.com/TuringCollegeSubmissions/jwerne-DS.v3.1.1.6/assets/167757597/8331dcb0-af0c-4596-8ef0-efda26726c40)


## How to Use the Project
The program follows the procedural programming design principle.
The procedure steps are:

**1.**	The user enters the **white figure** and its coordinates:

![image](https://github.com/TuringCollegeSubmissions/jwerne-DS.v3.1.1.6/assets/167757597/b80ad2d3-387f-40b7-b755-0c381209afe3)

The user input must follow the predefined format (see also chess board coordinates):
Figure name (e.g.: pawn) followed by a white space followed by the chess board coordinates (e.g.: b7).
The figure name input is case insensitive.
Invalid inputs result in reprompting.


**2.**	The user enters 1 to 16 coordinates for the **black figures**:
![image](https://github.com/TuringCollegeSubmissions/jwerne-DS.v3.1.1.6/assets/167757597/afd37c0b-680a-4e61-939c-504d466da479)

At least one black figure is required to be chosen.
In order to stop the prompting for the coordinates of a new black figure, the user has to enter: done
Invalid inputs result in reprompting.


**3.**	The board is printed with black and white figures, followed by the **list of black figures that can be taken** by the white figure (if any).

The white pieces are shown on the board as following:
-	King: k
-	Pawn: p

The black figures are shown on the board as: x

![image](https://github.com/TuringCollegeSubmissions/jwerne-DS.v3.1.1.6/assets/167757597/b653b7c6-1905-4b06-8d0c-782e0a1aa08b)



## Chess board coordinates

The coordinates on a chess board follow the perspective of the player with white figures.

The rows are identified with (from bottom to top) 1 to 8. 

The columns are identified with (from left to right) a to h.

The predefined format of entering the coordinates is then e.g. a3 or f5.


![image](https://github.com/TuringCollegeSubmissions/jwerne-DS.v3.1.1.6/assets/167757597/379ff7a3-9b7d-41c0-ad4c-50abf0b5eae9)


## List of functions

| Function | Description |
| ------ | ------ |
| ``` main() ``` | General procedural steps of the program |
| ``` ini_board() ```  | Initializes an empty chess board |
| ``` print_board() ``` | Prints the chess board current state |
| ``` choose_white() ```  | Prompts the user to select a white piece and its coordinates |
| ``` validation_choose_white() ``` | Validates the user input following on the predefined format |
| ``` choose_black() ```  | Prompts the user to select black pieces and their coordinates |
| ``` validation_choose_black() ``` | Validates the user input following on the predefined format |
| ``` update_board() ```  | Updates the board with a given piece and its position |
| ``` take_pieces() ``` | Lists the coordinates of pieces that can be taken by a given piece and its coordinates |
| ``` print_coordinates() ```  | Prints coordinates in the chess board format |

