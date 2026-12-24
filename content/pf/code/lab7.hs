module Main where

import Data.List (nub)
import Data.Maybe (fromJust)

-- #region prop
type Nume = String

data Prop
  = Var Nume
  | F
  | T
  | Not Prop
  | Prop :|: Prop
  | Prop :&: Prop
  | Prop :->: Prop        -- adăugat la exercițiul 8
  | Prop :<->: Prop       -- adăugat la exercițiul 8
  deriving Eq

infixr 2 :|:
infixr 3 :&:
infixr 1 :->:
infixr 1 :<->:
-- #endregion

-- #region formule
p1 :: Prop
p1 = (Var "P" :|: Var "Q") :&: (Var "P" :&: Var "Q")

p2 :: Prop
p2 = (Var "P" :|: Var "Q") :&: (Not (Var "P") :&: Not (Var "Q"))

p3 :: Prop
p3 = (Var "P" :&: (Var "Q" :|: Var "R"))
     :&: ((Not (Var "P") :|: Not (Var "Q")) :&: (Not (Var "P") :|: Not (Var "R")))
-- #endregion

-- #region show
instance Show Prop where
  show (Var n)    = n
  show F          = "F"
  show T          = "T"
  show (Not p)    = "(~" ++ show p ++ ")"
  show (p :|: q)  = "(" ++ show p ++ "|" ++ show q ++ ")"
  show (p :&: q)  = "(" ++ show p ++ "&" ++ show q ++ ")"
  show (p :->: q) = "(" ++ show p ++ "->" ++ show q ++ ")"
  show (p :<->: q) = "(" ++ show p ++ "<->" ++ show q ++ ")"
-- #endregion

type Env = [(Nume, Bool)]

impureLookup :: Eq a => a -> [(a, b)] -> b
impureLookup a = fromJust . lookup a

-- #region eval
eval :: Prop -> Env -> Bool
eval (Var n)     env = impureLookup n env
eval F           _   = False
eval T           _   = True
eval (Not p)     env = not (eval p env)
eval (p :|: q)   env = eval p env || eval q env
eval (p :&: q)   env = eval p env && eval q env
eval (p :->: q)  env = not (eval p env) || eval q env
eval (p :<->: q) env = eval p env == eval q env
-- #endregion

-- #region variabile
variabile :: Prop -> [Nume]
variabile = nub . toate
  where
    toate (Var n)     = [n]
    toate F           = []
    toate T           = []
    toate (Not p)     = toate p
    toate (p :|: q)   = toate p ++ toate q
    toate (p :&: q)   = toate p ++ toate q
    toate (p :->: q)  = toate p ++ toate q
    toate (p :<->: q) = toate p ++ toate q
-- #endregion

-- #region envs
envs :: [Nume] -> [Env]
envs []     = [[]]
envs (n:ns) = [ (n, b) : env | b <- [False, True], env <- envs ns ]
-- #endregion

-- #region satisfiabila
satisfiabila :: Prop -> Bool
satisfiabila p = or [ eval p env | env <- envs (variabile p) ]
-- #endregion

-- #region valida
valida :: Prop -> Bool
valida p = not (satisfiabila (Not p))
-- #endregion

-- #region echivalenta
echivalenta :: Prop -> Prop -> Bool
echivalenta p q = valida (p :<->: q)
-- #endregion

-- #region evalMaybe
evalMaybe :: Prop -> Env -> Maybe Bool
evalMaybe (Var n)     env = lookup n env
evalMaybe F           _   = Just False
evalMaybe T           _   = Just True
evalMaybe (Not p)     env = not <$> evalMaybe p env
evalMaybe (p :|: q)   env = (||) <$> evalMaybe p env <*> evalMaybe q env
evalMaybe (p :&: q)   env = (&&) <$> evalMaybe p env <*> evalMaybe q env
evalMaybe (p :->: q)  env = (\a b -> not a || b) <$> evalMaybe p env <*> evalMaybe q env
evalMaybe (p :<->: q) env = (==) <$> evalMaybe p env <*> evalMaybe q env
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1" (map satisfiabila [p1, p2, p3] == [True, False, False])
  check "2" (show (Not (Var "P") :&: Var "Q") == "((~P)&Q)")
  check "3" (eval (Var "P" :|: Var "Q") [("P", True), ("Q", False)])
  check "4" (variabile (Not (Var "P") :&: Var "Q") == ["P", "Q"] && variabile p3 == ["P","Q","R"])
  check "5" (envs ["P","Q"] == [[("P",False),("Q",False)],[("P",False),("Q",True)],[("P",True),("Q",False)],[("P",True),("Q",True)]])
  check "6" (satisfiabila (Not (Var "P") :&: Var "Q") && not (satisfiabila (Not (Var "P") :&: Var "P")))
  check "7" (not (valida (Not (Var "P") :&: Var "Q")) && valida (Not (Var "P") :|: Var "P"))
  check "8" (valida (Var "P" :->: Var "P") && show (Var "P" :->: Var "Q") == "(P->Q)" && [eval (Var "P" :->: Var "Q") e | e <- envs ["P","Q"]] == [True,True,False,True])
  check "9" (((Var "P" :&: Var "Q") `echivalenta` Not (Not (Var "P") :|: Not (Var "Q"))) && not (Var "P" `echivalenta` Var "Q")
             && ((Var "R" :|: Not (Var "R")) `echivalenta` (Var "Q" :|: Not (Var "Q"))))
  check "extra" (evalMaybe (Var "P" :&: Var "X") [("P", True)] == Nothing && evalMaybe (Not (Var "P")) [("P", True)] == Just False)
