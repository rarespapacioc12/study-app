module Main where

import Data.List (permutations, subsequences)

-- #region permutari
nrPermutari = length (permutations [1, 2, 3, 4])   -- 24, adică 4!
primele     = take 2 (permutations "abc")          -- ["abc","bac"]
-- #endregion

-- #region subsecvente
toate = subsequences [1, 2, 3]
-- [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]
-- #endregion

-- #region indentare
double :: Integer -> Integer
double x =
  x + x      -- corpul trebuie să înceapă mai la dreapta decât "double"
-- #endregion

-- #region maxim
maxim :: Integer -> Integer -> Integer
maxim x y =
  if x > y
    then x
    else y
-- #endregion

-- #region maxim3
maxim3 :: Integer -> Integer -> Integer -> Integer
maxim3 x y z =
  if x >= y && x >= z
    then x
    else
      if y >= z
        then y
        else z
-- #endregion

-- #region maxim4
maxim4 :: Integer -> Integer -> Integer -> Integer -> Integer
maxim4 x y z t =
  let
    u = maxim x y
    v = maxim z t
  in
    maxim u v
-- #endregion

-- #region testMaxim4
testMaxim4 :: Integer -> Integer -> Integer -> Integer -> Bool
testMaxim4 x y z t =
  let m = maxim4 x y z t
  in m >= x && m >= y && m >= z && m >= t
-- #endregion

-- #region tipMaxim
maximGeneral x y = if x > y then x else y
-- :t maximGeneral
-- maximGeneral :: Ord a => a -> a -> a
-- #endregion

-- #region sumaPatrate
sumaPatrate :: Integer -> Integer -> Integer
sumaPatrate x y = x ^ 2 + y ^ 2
-- #endregion

-- #region paritate
paritate :: Integer -> String
paritate x = if even x then "par" else "impar"
-- #endregion

-- #region factorial
factorial :: Integer -> Integer
factorial 0 = 1
factorial n = n * factorial (n - 1)
-- #endregion

-- #region dublu
maiMareCaDublul :: Integer -> Integer -> Bool
maiMareCaDublul x y = x > 2 * y
-- #endregion

-- #region maxLista
maxLista :: [Integer] -> Integer
maxLista []     = error "maxLista: lista vida"
maxLista [x]    = x
maxLista (x:xs) = maxim x (maxLista xs)
-- #endregion

-- #region poly
poly :: Double -> Double -> Double -> Double -> Double
poly a b c x = a * x ^ 2 + b * x + c
-- #endregion

-- #region fizzbuzz
fizzbuzzIf :: Integer -> String
fizzbuzzIf n =
  if n `mod` 15 == 0 then "FizzBuzz"
  else if n `mod` 3 == 0 then "Fizz"
  else if n `mod` 5 == 0 then "Buzz"
  else ""

fizzbuzz :: Integer -> String
fizzbuzz n
  | n `mod` 15 == 0 = "FizzBuzz"
  | n `mod` 3 == 0  = "Fizz"
  | n `mod` 5 == 0  = "Buzz"
  | otherwise       = ""
-- #endregion

-- #region tribonacci
tribonacciCazuri :: Integer -> Integer
tribonacciCazuri n
  | n <= 2    = 1
  | n == 3    = 2
  | otherwise = tribonacciCazuri (n - 1) + tribonacciCazuri (n - 2) + tribonacciCazuri (n - 3)

tribonacci :: Integer -> Integer
tribonacci 1 = 1
tribonacci 2 = 1
tribonacci 3 = 2
tribonacci n = tribonacci (n - 1) + tribonacci (n - 2) + tribonacci (n - 3)
-- #endregion

-- #region binomial
binomial :: Integer -> Integer -> Integer
binomial _ 0 = 1
binomial 0 _ = 0
binomial n k = binomial (n - 1) k + binomial (n - 1) (k - 1)
-- #endregion

-- #region sumN
sumN :: Integer -> Integer
sumN 0 = 0
sumN n = n + sumN (n - 1)
-- #endregion

-- #region putere
putere :: Integer -> Integer -> Integer
putere _ 0 = 1
putere x y = x * putere x (y - 1)
-- #endregion

-- #region inmultire
inmultire :: Integer -> Integer -> Integer
inmultire _ 0 = 0
inmultire x y = x + inmultire x (y - 1)
-- #endregion

-- #region cifre
cifre :: Integer -> Integer
cifre x
  | x < 10    = x
  | otherwise = x `mod` 10 + cifre (x `div` 10)
-- #endregion

-- #region nrCifre
nrCifre :: Integer -> Integer
nrCifre x
  | x < 10    = 1
  | otherwise = 1 + nrCifre (x `div` 10)
-- #endregion

-- #region prodCifrePare
prodCifrePare :: Integer -> Integer
prodCifrePare x
  | x < 10    = factor x
  | otherwise = factor (x `mod` 10) * prodCifrePare (x `div` 10)
  where
    factor c = if even c then c else 1
-- #endregion

-- #region oglindit
oglindit :: Integer -> Integer
oglindit x = go x 0
  where
    go 0 acc = acc
    go n acc = go (n `div` 10) (acc * 10 + n `mod` 10)
-- #endregion

-- #region prim
prim :: Integer -> Bool
prim n = n >= 2 && faraDivizori 2
  where
    faraDivizori d
      | d * d > n      = True
      | n `mod` d == 0 = False
      | otherwise      = faraDivizori (d + 1)
-- #endregion

-- #region aparitii
aparitii :: Integer -> Integer -> Integer
aparitii c n
  | n < 10    = potrivire n
  | otherwise = potrivire (n `mod` 10) + aparitii c (n `div` 10)
  where
    potrivire x = if x == c then 1 else 0
-- #endregion

-- #region stergeCifra
stergeCifra :: Integer -> Integer -> Integer
stergeCifra n c
  | c < 0 || c > 9   = error "stergeCifra: al doilea argument nu este cifra"
  | n < 10           = if n == c then 0 else n
  | n `mod` 10 == c  = stergeCifra (n `div` 10) c
  | otherwise        = 10 * stergeCifra (n `div` 10) c + n `mod` 10
-- #endregion

-- #region ackermann
ackermann :: Integer -> Integer -> Integer
ackermann 0 n = n + 1
ackermann m 0 = ackermann (m - 1) 1
ackermann m n = ackermann (m - 1) (ackermann m (n - 1))
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "permutari" (nrPermutari == 24 && primele == ["abc", "bac"])
  check "subsecvente" (toate == [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]])
  check "double" (double 21 == 42)
  check "maxim3" (and [maxim3 x y z == maximum [x,y,z] | x <- [1..3], y <- [1..3], z <- [1..3]])
  check "maxim4" (and [maxim4 x y z t == maximum [x,y,z,t] && testMaxim4 x y z t | x <- [1..4], y <- [1..4], z <- [1..4], t <- [1..4]])
  check "maximGeneral" (maximGeneral 'a' 'z' == 'z')
  check "6a" (sumaPatrate 3 4 == 25)
  check "6b" (paritate 4 == "par" && paritate (-3) == "impar")
  check "6c" (factorial 5 == 120 && factorial 0 == 1)
  check "6d" (maiMareCaDublul 7 3 && not (maiMareCaDublul 6 3))
  check "6e" (maxLista [3,9,2] == 9 && maxLista [-5,-2] == -2)
  check "7" (poly 1 2 3 2 == 11)
  check "8" (map fizzbuzz [1,3,5,15] == ["","Fizz","Buzz","FizzBuzz"] && map fizzbuzz [1..60] == map fizzbuzzIf [1..60])
  check "9" (map tribonacci [1..8] == [1,1,2,4,7,13,24,44] && map tribonacci [1..12] == map tribonacciCazuri [1..12])
  check "10" (binomial 5 2 == 10 && map (binomial 4) [0..4] == [1,4,6,4,1])
  check "11" (sumN 10 == 55 && putere 2 10 == 1024 && inmultire 7 6 == 42 && cifre 1234 == 10)
  check "ba" (map nrCifre [0,9,10,12345] == [1,1,2,5])
  check "bb" (prodCifrePare 1234 == 8 && prodCifrePare 135 == 1 && prodCifrePare 0 == 0)
  check "bc" (oglindit 1234 == 4321 && oglindit 120 == 21)
  check "bd" (filter prim [0..30] == [2,3,5,7,11,13,17,19,23,29])
  check "be" (aparitii 1 11213 == 3 && aparitii 0 0 == 1)
  check "bf" (stergeCifra 12325 2 == 135 && stergeCifra 555 5 == 0)
  check "bg" (ackermann 2 3 == 9 && ackermann 3 3 == 61)
