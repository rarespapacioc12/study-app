module Main where

-- #region lab0
expresii :: (Bool, Integer, Bool, Bool, Int)
expresii = (even 3, 15 `div` 2, True || False, 10 /= 5, length [1,2,3])
-- #endregion

-- #region double-triple
myInt = 31415926535897932384626433832795028841971693993751058209749445923

double :: Integer -> Integer
double x = x + x

triple :: Integer -> Integer
triple x = x + x + x
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "double" (double 2000 == 4000)
  check "double myInt" (double myInt == 62831853071795864769252867665590057683943387987502116419498891846)
  check "triple myInt" (triple myInt == 3 * myInt)
  check "lab0" (expresii == (False, 7, True, True, 3))
