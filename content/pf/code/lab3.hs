module Main where

import Data.Char (digitToInt, isDigit)

-- #region verifL
verifL :: [Int] -> Bool
verifL l = even (length l)
-- #endregion

-- #region takefinal
takefinal :: [a] -> Int -> [a]
takefinal l n = drop (length l - n) l
-- #endregion

-- #region remove
remove :: [a] -> Int -> [a]
remove l n = take n l ++ drop (n + 1) l
-- #endregion

-- #region myreplicate
myreplicate :: Int -> a -> [a]
myreplicate n v
  | n <= 0    = []
  | otherwise = v : myreplicate (n - 1) v
-- #endregion

-- #region sumImp
sumImp :: [Int] -> Int
sumImp [] = 0
sumImp (h:t)
  | odd h     = h + sumImp t
  | otherwise = sumImp t
-- #endregion

-- #region totalLen
totalLen :: [String] -> Int
totalLen [] = 0
totalLen (s:t)
  | take 1 s == "A" = length s + totalLen t
  | otherwise       = totalLen t
-- #endregion

-- #region nrVocale
nrVocale :: [String] -> Int
nrVocale [] = 0
nrVocale (s:t)
  | s == reverse s = vocale s + nrVocale t
  | otherwise      = nrVocale t

vocale :: String -> Int
vocale [] = 0
vocale (c:cs)
  | c `elem` "aeiouAEIOU" = 1 + vocale cs
  | otherwise             = vocale cs
-- #endregion

-- #region dupaPare
dupaPare :: Int -> [Int] -> [Int]
dupaPare _ [] = []
dupaPare n (h:t)
  | even h    = h : n : dupaPare n t
  | otherwise = h : dupaPare n t
-- #endregion

-- #region divizori
divizori :: Int -> [Int]
divizori n = [d | d <- [1..n], n `mod` d == 0]
-- #endregion

-- #region listadiv
listadiv :: [Int] -> [[Int]]
listadiv l = [divizori x | x <- l]
-- #endregion

-- #region inInterval
inIntervalRec :: Int -> Int -> [Int] -> [Int]
inIntervalRec _ _ [] = []
inIntervalRec a b (h:t)
  | a <= h && h <= b = h : inIntervalRec a b t
  | otherwise        = inIntervalRec a b t

inIntervalComp :: Int -> Int -> [Int] -> [Int]
inIntervalComp a b l = [x | x <- l, a <= x, x <= b]
-- #endregion

-- #region pozitive
pozitiveRec :: [Int] -> Int
pozitiveRec [] = 0
pozitiveRec (h:t)
  | h > 0     = 1 + pozitiveRec t
  | otherwise = pozitiveRec t

pozitiveComp :: [Int] -> Int
pozitiveComp l = length [x | x <- l, x > 0]
-- #endregion

-- #region pozitiiImpare
pozitiiImpareRec :: [Int] -> [Int]
pozitiiImpareRec l = go l 0
  where
    go [] _ = []
    go (h:t) i
      | odd h     = i : go t (i + 1)
      | otherwise = go t (i + 1)

pozitiiImpareComp :: [Int] -> [Int]
pozitiiImpareComp l = [i | (i, x) <- zip [0..] l, odd x]
-- #endregion

-- #region multDigits
multDigitsRec :: String -> Int
multDigitsRec [] = 1
multDigitsRec (c:cs)
  | isDigit c = digitToInt c * multDigitsRec cs
  | otherwise = multDigitsRec cs

multDigitsComp :: String -> Int
multDigitsComp s = product [digitToInt c | c <- s, isDigit c]
-- #endregion

-- #region alegeri
-- toate felurile de a scoate un element: (elementul, ce rămâne)
alegeri :: [a] -> [(a, [a])]
alegeri []     = []
alegeri (x:xs) = (x, xs) : [(y, x : ys) | (y, ys) <- alegeri xs]
-- #endregion

-- #region permutari
permutari :: [a] -> [[a]]
permutari [] = [[]]
permutari l  = [x : p | (x, rest) <- alegeri l, p <- permutari rest]
  where
    alegeri []     = []
    alegeri (y:ys) = (y, ys) : [(z, y : zs) | (z, zs) <- alegeri ys]
-- #endregion

-- #region combinari
combinari :: [a] -> Int -> [[a]]
combinari _ 0      = [[]]
combinari [] _     = []
combinari (x:xs) k = [x : c | c <- combinari xs (k - 1)] ++ combinari xs k
-- #endregion

-- #region aranjamente
aranjamente :: [a] -> Int -> [[a]]
aranjamente _ 0 = [[]]
aranjamente l k = [x : a | (x, rest) <- alegeri l, a <- aranjamente rest (k - 1)]
  where
    alegeri []     = []
    alegeri (y:ys) = (y, ys) : [(z, y : zs) | (z, zs) <- alegeri ys]
-- #endregion

-- #region dame
type Pozitie = (Int, Int)   -- (linie, coloană)

dame :: Int -> Int -> [[Pozitie]]
dame n k = aseaza 1 k
  where
    aseaza _ 0 = [[]]
    aseaza l r
      | l > n     = []
      | otherwise =
          [ (l, c) : rest | rest <- aseaza (l + 1) (r - 1), c <- [1..n], sigura (l, c) rest ]
          ++ aseaza (l + 1) r            -- linia l rămâne goală
    sigura (l, c) rest = and [ c /= c' && abs (l - l') /= abs (c - c') | (l', c') <- rest ]
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1a" (verifL [1,2] && not (verifL [1]) && verifL [])
  check "1b" (takefinal [1..5] 2 == [4,5] && takefinal [1,2] 7 == [1,2] && takefinal "haskell" 3 == "ell")
  check "1c" (remove [10,20,30,40] 1 == [10,30,40] && remove "abc" 9 == "abc" && remove "abc" (-1) == "abc")
  check "2a" (myreplicate 3 'x' == "xxx" && null (myreplicate 0 1))
  check "2b" (sumImp [1,2,3,-5] == -1 && sumImp [] == 0)
  check "2c" (totalLen ["Ana","are","Avion",""] == 8)
  check "3" (nrVocale ["sos","civic","palton","desen","aerisirea"] == 9)
  check "4" (dupaPare 3 [1,2,3,4,5,6] == [1,2,3,3,4,3,5,6,3])
  check "5" (divizori 4 == [1,2,4])
  check "6" (listadiv [1,4,6,8] == [[1],[1,2,4],[1,2,3,6],[1,2,4,8]])
  check "7" (inIntervalRec 5 10 [1..15] == [5..10] && inIntervalComp 5 10 [1,3,5,2,8,-1] == [5,8] && inIntervalRec 5 10 [1,3,5,2,8,-1] == [5,8])
  check "8" (pozitiveRec [0,1,-3,-2,8,-1,6] == 3 && pozitiveComp [0,1,-3,-2,8,-1,6] == 3)
  check "9" (pozitiiImpareRec [0,1,-3,-2,8,-1,6,1] == [1,2,5,7] && pozitiiImpareComp [0,1,-3,-2,8,-1,6,1] == [1,2,5,7])
  check "10" (multDigitsRec "The time is 4:25" == 40 && multDigitsComp "No digits here!" == 1 && multDigitsComp "The time is 4:25" == 40)
  check "11" (permutari [1,2,3] == [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]])
  check "12" (combinari [1,2,3,4] 2 == [[1,2],[1,3],[1,4],[2,3],[2,4],[3,4]])
  check "13" (aranjamente [1,2,3] 2 == [[1,2],[1,3],[2,1],[2,3],[3,1],[3,2]] && length (aranjamente [1..5] 3) == 60)
  check "14" (length (dame 8 8) == 92 && length (dame 4 4) == 2 && length (dame 3 2) == 8)
