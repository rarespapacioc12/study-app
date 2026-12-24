module Main where

-- #region sumaPatrate
sumaPatrateImpare :: [Int] -> Int
sumaPatrateImpare = foldr (+) 0 . map (^2) . filter odd
-- #endregion

-- #region toateTrue
toateTrue :: [Bool] -> Bool
toateTrue = foldr (&&) True
-- #endregion

-- #region allVerifies
allVerifies :: (Int -> Bool) -> [Int] -> Bool
allVerifies p = foldr (\x acc -> p x && acc) True
-- #endregion

-- #region anyVerifies
anyVerifies :: (Int -> Bool) -> [Int] -> Bool
anyVerifies p = foldr (\x acc -> p x || acc) False
-- #endregion

-- #region mapfilter
mapFoldr :: (a -> b) -> [a] -> [b]
mapFoldr f = foldr (\x acc -> f x : acc) []

filterFoldr :: (a -> Bool) -> [a] -> [a]
filterFoldr p = foldr (\x acc -> if p x then x : acc else acc) []
-- #endregion

-- #region listToInt
listToInt :: [Integer] -> Integer
listToInt = foldl (\acc c -> acc * 10 + c) 0
-- #endregion

-- #region rmChar
rmChar :: Char -> String -> String
rmChar c = filter (/= c)
-- #endregion

-- #region rmCharsRec
rmCharsRec :: String -> String -> String
rmCharsRec []     s = s
rmCharsRec (c:cs) s = rmCharsRec cs (rmChar c s)
-- #endregion

-- #region rmCharsFold
rmCharsFold :: String -> String -> String
rmCharsFold cs s = foldr rmChar s cs
-- #endregion

-- #region myReverse
myReverse :: [Int] -> [Int]
myReverse = foldl (\acc x -> x : acc) []
-- #endregion

-- #region myElem
myElem :: Int -> [Int] -> Bool
myElem y = foldr (\x acc -> x == y || acc) False
-- #endregion

-- #region myUnzip
myUnzip :: [(a, b)] -> ([a], [b])
myUnzip = foldr (\(x, y) (xs, ys) -> (x : xs, y : ys)) ([], [])
-- #endregion

-- #region union
union :: [Int] -> [Int] -> [Int]
union xs ys = foldr (\x acc -> if myElem x acc then acc else x : acc) [] (xs ++ ys)
-- #endregion

-- #region intersect
intersect :: [Int] -> [Int] -> [Int]
intersect xs ys =
  foldr (\x acc -> if myElem x ys && not (myElem x acc) then x : acc else acc) [] xs
-- #endregion

-- #region permutations
permutations :: [Int] -> [[Int]]
permutations = foldr (\x ps -> concat (map (insereaza x) ps)) [[]]
  where
    -- pune x pe fiecare poziție posibilă din ys
    insereaza x ys = map (\i -> take i ys ++ x : drop i ys) [0 .. length ys]
-- #endregion

-- #region prim
type Nod = Int

infinity :: Double
infinity = 1 / 0

-- nodurile, costul fiecărei perechi -> muchiile (părinte, nod, cost) ale arborelui
prim :: [Nod] -> (Nod -> Nod -> Double) -> [(Nod, Nod, Double)]
prim []       _    = []
prim (s:rest) cost = muchii
  where
    (_, _, muchii) = foldl pas (\v -> (cost s v, s), rest, []) rest
    -- dist v = (costul cel mai mic până la arbore, capătul din arbore)
    pas (dist, ramase, ms) _ =
      let u      = foldr1 (\a b -> if dist a <= dist b then a else b) ramase
          (c, p) = dist u
      in ( \v -> min (dist v) (cost u v, u)
         , filter (/= u) ramase
         , ms ++ [(p, u, c)] )
-- #endregion

graf :: Nod -> Nod -> Double
graf a b = maybe infinity id (lookup (min a b, max a b) [((1,2),1),((1,3),4),((2,3),2),((2,4),7),((3,4),3)])

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1" (sumaPatrateImpare [1..5] == 35)
  check "2" (toateTrue [True,True] && not (toateTrue [True,False]) && toateTrue [])
  check "3" (allVerifies even [2,4] && not (allVerifies even [2,3]))
  check "4" (anyVerifies even [1,2] && not (anyVerifies even []) && anyVerifies (> 10) [1..])
  check "5" (mapFoldr show [1,2] == ["1","2"] && filterFoldr odd [1..5] == [1,3,5] && take 2 (mapFoldr (+1) [1..]) == [2,3])
  check "6" (listToInt [2,3,4,5] == 2345)
  check "7" (rmChar 'o' "fotbal" == "ftbal" && rmCharsRec ['a'..'l'] "fotbal" == "ot" && rmCharsFold ['a'..'l'] "fotbal" == "ot")
  check "8" (myReverse [1,2,3] == [3,2,1])
  check "9" (myElem 3 [1,2,3] && not (myElem 4 [1,2,3]))
  check "10" (myUnzip [(1,'a'),(2,'b')] == ([1,2],"ab"))
  check "11" (union [1,2,2] [2,3] == [1,2,3])
  check "12" (intersect [1,2,2,3] [2,3,4] == [2,3])
  check "13" (length (permutations [1..4]) == 24 && permutations [1,2,3] == [[1,2,3],[2,1,3],[2,3,1],[1,3,2],[3,1,2],[3,2,1]])
  check "14" (prim [1,2,3,4] graf == [(1,2,1),(2,3,2),(3,4,3)])
