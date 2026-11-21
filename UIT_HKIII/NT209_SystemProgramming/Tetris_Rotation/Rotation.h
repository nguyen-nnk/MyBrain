#ifndef TETRIS_ROTATION_H
#define TETRIS_ROTATION_H

#include <cstddef>

// A small, header-only rotation module for 4x4 Tetrominoes.
// The board must contain only fixed blocks (the active block has been erased).
namespace tetris {

// Returns true if rotation succeeded. On failure, shape is not modified.
// (x, y) is the top-left corner of the 4x4 shape in board coordinates.
// The outermost board cells are treated as walls, matching CodeTetris.cpp.
template <std::size_t Height, std::size_t Width>
bool tryRotateClockwise(char (&shape)[4][4],
                        const char (&board)[Height][Width],
                        int x, int y) {
    char rotated[4][4];

    // 90 degrees clockwise: (row, col) -> (col, 3 - row).
    for (int row = 0; row < 4; ++row) {
        for (int col = 0; col < 4; ++col) {
            rotated[col][3 - row] = shape[row][col];
        }
    }

    // Validate ALL occupied cells before changing the active shape.
    for (int row = 0; row < 4; ++row) {
        for (int col = 0; col < 4; ++col) {
            if (rotated[row][col] == ' ') continue;

            const int boardX = x + col;
            const int boardY = y + row;
            if (boardX < 1 || boardX >= static_cast<int>(Width) - 1 ||
                boardY < 1 || boardY >= static_cast<int>(Height) - 1) {
                return false;
            }
            if (board[boardY][boardX] != ' ') {
                return false;
            }
        }
    }

    // Commit: the rotated shape is known to fit.
    for (int row = 0; row < 4; ++row) {
        for (int col = 0; col < 4; ++col) {
            shape[row][col] = rotated[row][col];
        }
    }
    return true;
}

} // namespace tetris

#endif // TETRIS_ROTATION_H
