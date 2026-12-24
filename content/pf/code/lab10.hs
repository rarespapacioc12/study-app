{-# LANGUAGE MultiParamTypeClasses, FlexibleInstances #-}
module Main where

data Tree
  = Empty
  | Node Int Tree Tree Tree

extree :: Tree
extree = Node 4 (Node 5 Empty Empty Empty)
                (Node 3 Empty Empty (Node 1 Empty Empty Empty)) Empty

class ArbInfo t where
  level    :: t -> Int
  sumval   :: t -> Int
  nrFrunze :: t -> Int

-- #region arbInfo
instance ArbInfo Tree where
  level Empty          = 0
  level (Node _ a b c) = 1 + maximum [level a, level b, level c]

  sumval Empty          = 0
  sumval (Node x a b c) = x + sumval a + sumval b + sumval c

  nrFrunze Empty                      = 0
  nrFrunze (Node _ Empty Empty Empty) = 1
  nrFrunze (Node _ a b c)             = nrFrunze a + nrFrunze b + nrFrunze c
-- #endregion

class Scalar a where
  zero    :: a
  one     :: a
  adds    :: a -> a -> a
  mult    :: a -> a -> a
  negates :: a -> a
  recips  :: a -> a

-- #region scalar
instance Scalar Double where
  zero    = 0
  one     = 1
  adds    = (+)
  mult    = (*)
  negates = negate
  recips  = recip

-- corpul cu două elemente: adunarea e "sau exclusiv", înmulțirea e "și"
instance Scalar Bool where
  zero    = False
  one     = True
  adds    = (/=)
  mult    = (&&)
  negates = id
  recips  = id            -- are sens doar pentru True, fiindcă 0 nu are invers
-- #endregion

class (Scalar a) => Vector v a where
  zerov   :: v a
  onev    :: v a
  addv    :: v a -> v a -> v a
  smult   :: a -> v a -> v a
  negatev :: v a -> v a

-- #region vector
data V2 a = V2 a a   deriving (Show, Eq)
data V3 a = V3 a a a deriving (Show, Eq)

instance Scalar a => Vector V2 a where
  zerov                     = V2 zero zero
  onev                      = V2 one one
  addv (V2 x y) (V2 x' y')  = V2 (adds x x') (adds y y')
  smult k (V2 x y)          = V2 (mult k x) (mult k y)
  negatev (V2 x y)          = V2 (negates x) (negates y)

instance Scalar a => Vector V3 a where
  zerov                          = V3 zero zero zero
  onev                           = V3 one one one
  addv (V3 x y z) (V3 x' y' z')  = V3 (adds x x') (adds y y') (adds z z')
  smult k (V3 x y z)             = V3 (mult k x) (mult k y) (mult k z)
  negatev (V3 x y z)             = V3 (negates x) (negates y) (negates z)
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1" ((level extree, sumval extree, nrFrunze extree) == (3, 13, 2))
  check "2" (adds 2 (3 :: Double) == 5 && mult 4 (recips 4) == (1 :: Double) && and [adds b (negates b) == (zero :: Bool) | b <- [True, False]] && mult True (recips True) == (one :: Bool))
  let v = V2 1 2 :: V2 Double
      w = V3 1 2 3 :: V3 Double
  check "3" (addv v (V2 3 4) == V2 4 6 && smult 2 v == V2 2 4 && addv v (negatev v) == zerov && smult 3 onev == V3 3 3 (3 :: Double) && addv w (negatev w) == zerov)
