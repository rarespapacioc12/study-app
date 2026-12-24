module Main where

import Data.List (group, sort)

-- #region selectii
s1 = [ x^2 | x <- [1..10], x `rem` 3 == 2 ]
s2 = [ (x,y) | x <- [1..5], y <- [x..(x+2)] ]
s3 = [ (x,y) | x <- [1..3], let k = x^2, y <- [1..k] ]
s4 = [ x | x <- "Facultatea de Matematica si Informatica", elem x ['A'..'Z'] ]
s5 = [ [x..y] | x <- [1..5], y <- [1..5], x < y ]
-- #endregion

-- #region zip
produs   = [(x,y) | x <- [1..5], y <- [1..3]]   -- 15 perechi
perechi  = zip [1..5] [1..3]                    -- [(1,1),(2,2),(3,3)]
-- #endregion

-- #region factori
factori :: Int -> [Int]
factori n = [d | d <- [1..n], n `rem` d == 0]
-- #endregion

-- #region prim
prim :: Int -> Bool
prim n = factori n == [1, n]
-- #endregion

-- #region numerePrime
numerePrime :: Int -> [Int]
numerePrime n = [x | x <- [2..n], prim x]
-- #endregion

-- #region myzip3
myzip3 :: [a] -> [b] -> [c] -> [(a, b, c)]
myzip3 (x:xs) (y:ys) (z:zs) = (x, y, z) : myzip3 xs ys zs
myzip3 _      _      _      = []
-- #endregion

-- #region mapuri
m1 = map (\x -> 2 * x) [1..10]
m2 = map (1 `elem`) [[2,3], [1,2]]
m3 = map (`elem` [2,3]) [1,3,4,5]
-- #endregion

-- #region firstEl
firstEl :: [(a, b)] -> [a]
firstEl = map fst
-- #endregion

-- #region sumList
sumList :: [[Int]] -> [Int]
sumList = map sum
-- #endregion

-- #region prel2
prel2 :: [Int] -> [Int]
prel2 = map (\x -> if even x then x `div` 2 else 2 * x)
-- #endregion

-- #region contin
contin :: Char -> [String] -> [String]
contin c = filter (elem c)
-- #endregion

-- #region patrateImpare
patrateImpare :: [Int] -> [Int]
patrateImpare = map (^2) . filter odd
-- #endregion

-- #region patratePozImpare
patratePozImpare :: [Int] -> [Int]
patratePozImpare l = map (\(_, x) -> x^2) (filter (\(i, _) -> odd i) (zip [0..] l))
-- #endregion

-- #region numaiVocale
numaiVocale :: [String] -> [String]
numaiVocale = map (filter (`elem` "aeiouAEIOU"))
-- #endregion

-- #region mymapfilter
mymap :: (a -> b) -> [a] -> [b]
mymap _ []     = []
mymap f (x:xs) = f x : mymap f xs

myfilter :: (a -> Bool) -> [a] -> [a]
myfilter _ [] = []
myfilter p (x:xs)
  | p x       = x : myfilter p xs
  | otherwise = myfilter p xs
-- #endregion

-- #region xsi0
type Config = String          -- celulele pe rând; ' ' înseamnă celulă goală

step :: Char -> Config -> [Config]
step p c = [ take i c ++ p : drop (i + 1) c | (i, ' ') <- zip [0..] c ]

next :: Char -> [Config] -> [Config]
next p cs = concat (map (step p) cs)

-- liniile câștigătoare ale unei table n x n x ... (d dimensiuni), ca liste de indici
linii :: Int -> Int -> [[Int]]
linii n d =
  [ [ index (zipWith (\s v -> s + t * v) start dir) | t <- [0 .. n - 1] ]
  | dir <- directii, start <- mapM porniri dir ]
  where
    directii = [ v | v <- mapM (const [0, 1, -1]) [1 .. d], take 1 (dropWhile (== 0) v) == [1] ]
    porniri 0 = [0 .. n - 1]
    porniri 1 = [0]
    porniri _ = [n - 1]
    index = foldl (\acc x -> acc * n + x) 0

castiga :: [[Int]] -> Char -> Config -> Bool
castiga ls p c = any (all (\i -> c !! i == p)) ls

win :: [[Int]] -> Char -> [Config] -> [Config]
win ls p = filter (castiga ls p)

-- toate configurațiile finale distincte câștigate de X, respectiv de 0
joc :: Int -> Int -> ([Config], [Config])
joc n d = go 'X' [replicate (n ^ d) ' ']
  where
    ls = linii n d
    go _ [] = ([], [])
    go p cs =
      let noi      = map head (group (sort (next p cs)))   -- fără repetări
          gata     = win ls p noi
          (xs, os) = go (if p == 'X' then '0' else 'X') (filter (not . castiga ls p) noi)
      in if p == 'X' then (gata ++ xs, os) else (xs, gata ++ os)
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1" (s1 == [4,25,64] && length s2 == 15 && take 4 s2 == [(1,1),(1,2),(1,3),(2,2)] && length s3 == 14 && s4 == "FMI"
             && s5 == [[1,2],[1,2,3],[1,2,3,4],[1,2,3,4,5],[2,3],[2,3,4],[2,3,4,5],[3,4],[3,4,5],[4,5]])
  check "zip" (length produs == 15 && perechi == [(1,1),(2,2),(3,3)])
  check "2" (factori 12 == [1,2,3,4,6,12])
  check "3" (prim 7 && not (prim 1) && not (prim 9))
  check "4" (numerePrime 20 == [2,3,5,7,11,13,17,19])
  check "5" (myzip3 [1,2,3] [1,2] [1,2,3,4] == [(1,1,1),(2,2,2)])
  check "map" (m1 == [2,4..20] && m2 == [False,True] && m3 == [False,True,False,False])
  check "6" (firstEl [('a',3),('b',2),('c',1)] == "abc")
  check "7" (sumList [[1,3],[2,4,5],[],[1,3,5,6]] == [4,11,0,15])
  check "8" (prel2 [2,4,5,6] == [1,2,10,3])
  check "9" (contin 'a' ["ana","bob","mac"] == ["ana","mac"])
  check "10" (patrateImpare [1,2,3,4,5] == [1,9,25])
  check "11" (patratePozImpare [1,2,3,4,5] == [4,16])
  check "12" (numaiVocale ["laboratorul","PrgrAmare","DEclarativa"] == ["aoaou","Aae","Eaaia"])
  check "13" (mymap show [1,2] == ["1","2"] && myfilter even [1..6] == [2,4,6] && null (mymap (+1) []))
  check "xsi0 step" (step 'X' "X0 X0   0" == ["X0XX0   0","X0 X0X  0","X0 X0 X 0","X0 X0  X0"])
  check "xsi0 linii" (length (linii 3 2) == 8 && length (linii 3 3) == 49 && length (linii 4 2) == 10)
  let (xs, os) = joc 3 2
  check "xsi0 joc" (length xs == 626 && length os == 316)
