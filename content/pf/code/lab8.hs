module Main where

import Data.List (intercalate)

data Expr
  = Const Int
  | Expr :+: Expr
  | Expr :*: Expr
  deriving Eq

data Operation = Add | Mult deriving (Eq, Show)

data Tree
  = Lf Int
  | Node Operation Tree Tree
  deriving (Eq, Show)

-- #region showExpr
instance Show Expr where
  show (Const n)   = show n
  show (e1 :+: e2) = "(" ++ show e1 ++ "+" ++ show e2 ++ ")"
  show (e1 :*: e2) = "(" ++ show e1 ++ "*" ++ show e2 ++ ")"
-- #endregion

-- #region evalExp
evalExp :: Expr -> Int
evalExp (Const n)   = n
evalExp (e1 :+: e2) = evalExp e1 + evalExp e2
evalExp (e1 :*: e2) = evalExp e1 * evalExp e2
-- #endregion

-- #region evalArb
evalArb :: Tree -> Int
evalArb (Lf n)           = n
evalArb (Node Add  l r)  = evalArb l + evalArb r
evalArb (Node Mult l r)  = evalArb l * evalArb r
-- #endregion

-- #region expToArb
expToArb :: Expr -> Tree
expToArb (Const n)   = Lf n
expToArb (e1 :+: e2) = Node Add  (expToArb e1) (expToArb e2)
expToArb (e1 :*: e2) = Node Mult (expToArb e1) (expToArb e2)
-- #endregion

data Punct = Pt [Int]

data Arb = Vid | F Int | N Arb Arb
  deriving (Show, Eq)

class ToFromArb a where
  toArb   :: a -> Arb
  fromArb :: Arb -> a

-- #region showPunct
instance Show Punct where
  show (Pt xs) = "(" ++ intercalate ", " (map show xs) ++ ")"
-- #endregion

-- #region toFromArb
instance ToFromArb Punct where
  toArb (Pt xs) = foldr (\x acc -> N (F x) acc) Vid xs

  fromArb arb = Pt (frontiera arb)
    where
      frontiera Vid     = []
      frontiera (F x)   = [x]
      frontiera (N l r) = frontiera l ++ frontiera r
-- #endregion

data Geo a = Square a | Rectangle a a | Circle a
  deriving Show

class GeoOps g where
  perimeter :: (Floating a) => g a -> a
  area      :: (Floating a) => g a -> a

-- #region geoOps
instance GeoOps Geo where
  perimeter (Square l)      = 4 * l
  perimeter (Rectangle a b) = 2 * (a + b)
  perimeter (Circle r)      = 2 * pi * r

  area (Square l)      = l * l
  area (Rectangle a b) = a * b
  area (Circle r)      = pi * r * r
-- #endregion

-- #region eqGeo
instance (Eq a, Floating a) => Eq (Geo a) where
  g1 == g2 = perimeter g1 == perimeter g2
-- #endregion

exp1 = (Const 2 :*: Const 3) :+: (Const 0 :*: Const 5)
exp2 = Const 2 :*: (Const 3 :+: Const 4)
exp3 = Const 4 :+: (Const 3 :*: Const 3)
exp4 = ((Const 1 :*: Const 2) :*: (Const 3 :+: Const 1)) :*: Const 2
arb1 = Node Add (Node Mult (Lf 2) (Lf 3)) (Node Mult (Lf 0)(Lf 5))
arb2 = Node Mult (Lf 2) (Node Add (Lf 3)(Lf 4))
arb3 = Node Add (Lf 4) (Node Mult (Lf 3)(Lf 3))
arb4 = Node Mult (Node Mult (Node Mult (Lf 1) (Lf 2)) (Node Add (Lf 3)(Lf 1))) (Lf 2)

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1.1" (show exp1 == "((2*3)+(0*5))")
  check "1.2" (map evalExp [exp1, exp2, exp3, exp4] == [6, 14, 13, 16])
  check "1.3" (map evalArb [arb1, arb2, arb3, arb4] == [6, 14, 13, 16])
  check "1.4" (map expToArb [exp1, exp2, exp3, exp4] == [arb1, arb2, arb3, arb4])
  check "2.1" (show (Pt [1,2,3]) == "(1, 2, 3)" && show (Pt []) == "()")
  check "2.2" (toArb (Pt [1,2,3]) == N (F 1) (N (F 2) (N (F 3) Vid)) && show (fromArb (N (F 1) (N (F 2) (N (F 3) Vid))) :: Punct) == "(1, 2, 3)")
  check "3.1" (perimeter (Rectangle 3 4) == 14 && area (Square 5) == 25 && abs (area (Circle 2) - 12.566370614359172) < 1e-9)
  check "3.2" (Square 3 == Rectangle 2 4 && Square 1 /= Square 2)
