module Main where

import Data.Char (isDigit, ord)

-- #region squares
squaresRec :: [Int] -> [Int]
squaresRec []     = []
squaresRec (x:xs) = x * x : squaresRec xs

squaresComp :: [Int] -> [Int]
squaresComp xs = [ x * x | x <- xs ]

squaresMap :: [Int] -> [Int]
squaresMap = map (\x -> x * x)
-- #endregion

-- #region ords
ordsRec :: [Char] -> [Int]
ordsRec []     = []
ordsRec (c:cs) = ord c : ordsRec cs

ordsComp :: [Char] -> [Int]
ordsComp cs = [ ord c | c <- cs ]

ordsMap :: [Char] -> [Int]
ordsMap = map ord
-- #endregion

-- #region positives
positivesRec :: [Int] -> [Int]
positivesRec [] = []
positivesRec (x:xs)
  | x > 0     = x : positivesRec xs
  | otherwise = positivesRec xs

positivesComp :: [Int] -> [Int]
positivesComp xs = [ x | x <- xs, x > 0 ]

positivesFilter :: [Int] -> [Int]
positivesFilter = filter (> 0)
-- #endregion

-- #region digits
digits :: [Char] -> [Char]
digits = filter isDigit
-- #endregion

-- #region sumaPatratePozitive
f :: [Int] -> Int
f = foldr (+) 0 . map (^2) . filter (> 0)
-- #endregion

-- #region compose
compose :: [a -> a] -> (a -> a)
compose = foldr (.) id
-- #endregion

-- #region rev
rev :: [a] -> [a]
rev = foldl (<:>) []
  where (<:>) = flip (:)
-- #endregion

-- #region myElem
myElemRec :: Eq a => a -> [a] -> Bool
myElemRec _ []     = False
myElemRec x (y:ys) = x == y || myElemRec x ys

myElemComp :: Eq a => a -> [a] -> Bool
myElemComp x ys = or [ x == y | y <- ys ]

myElemFold :: Eq a => a -> [a] -> Bool
myElemFold x ys = foldr (||) False (map (x ==) ys)
-- #endregion

-- #region scoreBox
data ScoreBox a = ScoreBox Int a deriving (Eq, Show)

instance Functor ScoreBox where
  fmap g (ScoreBox s x) = ScoreBox s (g x)   -- scorul nu se schimbă
-- #endregion

-- #region foldable
data BinaryTree a
  = Leaf a
  | Node (BinaryTree a) (BinaryTree a)
  deriving Show

foldTree :: (a -> b -> b) -> b -> BinaryTree a -> b
foldTree g i (Leaf x)   = g x i
foldTree g i (Node l r) = foldTree g (foldTree g i r) l

instance Foldable BinaryTree where
  foldr = foldTree

foldMapCuFoldr :: (Foldable t, Monoid m) => (a -> m) -> t a -> m
foldMapCuFoldr g = foldr ((<>) . g) mempty
-- #endregion

-- #region maybeDeDouaOri
g :: Int -> Maybe Int
g x = if x < 0 then Nothing else Just (x + 1)

deDouaOri :: Int -> Maybe Int
deDouaOri x = g x >>= g
-- #endregion

-- #region writer
newtype Writer log a = Writer { runWriter :: (a, log) }

h :: Int -> Writer String Int
h x = if x < 0 then Writer (-x, "negativ") else Writer (x, "pozitiv")

-- aplică h de două ori și lipește mesajele
hh :: Int -> Writer String Int
hh x =
  let (y, log1) = runWriter (h x)
      (z, log2) = runWriter (h y)
  in Writer (z, log1 ++ log2)
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "squares" (all (== [1,4,9]) [squaresRec [1,-2,3], squaresComp [1,-2,3], squaresMap [1,-2,3]])
  check "ords" (all (== [97,50,99,51]) [ordsRec "a2c3", ordsComp "a2c3", ordsMap "a2c3"])
  check "positives" (all (== [1,3]) [positivesRec [1,-2,3], positivesComp [1,-2,3], positivesFilter [1,-2,3]])
  check "digits" (digits "a2c3" == "23")
  check "f" (f [1,-2,3] == 10)
  check "compose" (compose [(+1), (^2)] 3 == 10)
  check "rev" (rev "abc" == "cba")
  check "myElem" (and [k 'o' "word" && not (k 'x' "word") | k <- [myElemRec, myElemComp, myElemFold]])
  let b = ScoreBox 0 5
  check "scoreBox" (fmap ((+1) . (*2)) b == fmap (+1) (fmap (*2) b) && fmap id b == b)
  let t = Node (Node (Leaf "1") (Leaf "2")) (Node (Leaf "3") (Leaf "4"))
  check "foldable" (foldr (++) [] t == "1234" && foldMapCuFoldr id t == "1234" && foldMap id t == "1234" && maximum t == "4" && length t == 4)
  check "maybe" (deDouaOri 0 == Just 2 && deDouaOri (-1) == Nothing)
  check "writer" (runWriter (hh (-3)) == (3, "negativpozitiv"))
