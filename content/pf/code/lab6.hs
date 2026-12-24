module Main where

-- #region fruct
data Fruct
  = Mar String Bool
  | Portocala String Int
-- #endregion

listaFructe = [Mar "Ionatan" False, Portocala "Sanguinello" 10, Portocala "Valencia" 22,
  Mar "Golden Delicious" True, Portocala "Sanguinello" 15, Portocala "Moro" 12,
  Portocala "Tarocco" 3, Portocala "Moro" 12, Portocala "Valencia" 2,
  Mar "Golden Delicious" False, Mar "Golden" False, Mar "Golden" True]

-- #region ePortocalaDeSicilia
ePortocalaDeSicilia :: Fruct -> Bool
ePortocalaDeSicilia (Portocala soi _) = soi `elem` ["Tarocco", "Moro", "Sanguinello"]
ePortocalaDeSicilia (Mar _ _)         = False
-- #endregion

-- #region nrFeliiSicilia
nrFeliiSicilia :: [Fruct] -> Int
nrFeliiSicilia fs = sum [ felii | f@(Portocala _ felii) <- fs, ePortocalaDeSicilia f ]
-- #endregion

-- #region nrMereViermi
nrMereViermi :: [Fruct] -> Int
nrMereViermi fs = length [ () | Mar _ True <- fs ]
-- #endregion

-- #region animal
type NumeA = String
type Rasa  = String

data Animal = Pisica NumeA | Caine NumeA Rasa
  deriving Show
-- #endregion

-- #region vorbeste
vorbeste :: Animal -> String
vorbeste (Pisica _)  = "Meow!"
vorbeste (Caine _ _) = "Woof!"
-- #endregion

-- #region rasa
rasa :: Animal -> Maybe String
rasa (Caine _ r) = Just r
rasa (Pisica _)  = Nothing
-- #endregion

data Linie = L [Int]
  deriving Show
data Matrice = M [Linie]
  deriving Show

-- #region verifica
verifica :: Matrice -> Int -> Bool
verifica (M linii) n = foldr (\(L xs) acc -> sum xs == n && acc) True linii
-- #endregion

-- #region doarPozN
doarPozN :: Matrice -> Int -> Bool
doarPozN (M linii) n = and [ all (> 0) xs | L xs <- linii, length xs == n ]
-- #endregion

-- #region corect
corect :: Matrice -> Bool
corect (M [])           = True
corect (M (L xs : rest)) = and [ length ys == length xs | L ys <- rest ]
-- #endregion

-- #region turtle
-- a) poziția și orientarea
data Orientare = N | NE | E | SE | S | SV | V | NV
  deriving (Show, Eq, Enum, Bounded)

data Turtle = Turtle (Int, Int) Orientare
  deriving (Show, Eq)

-- b), c), e) acțiuni și comenzi, cu extensiile Seq și Wait
data Action  = Step | Turn | Seq Command Command
data Command = Do Action | Repeat Int Action | Wait

turn :: Orientare -> Orientare
turn o = if o == maxBound then minBound else succ o      -- 45 de grade, în sensul acelor

step :: Turtle -> Turtle
step (Turtle (x, y) o) = Turtle (x + dx, y + dy) o
  where
    (dx, dy) = case o of
      N -> (0, 1);  NE -> (1, 1);   E -> (1, 0);  SE -> (1, -1)
      S -> (0, -1); SV -> (-1, -1); V -> (-1, 0); NV -> (-1, 1)

act :: Turtle -> Action -> Turtle
act t              Step        = step t
act (Turtle p o)   Turn        = Turtle p (turn o)
act t              (Seq c1 c2) = run (run t c1) c2

run :: Turtle -> Command -> Turtle
run t Wait         = t
run t (Do a)       = act t a
run t (Repeat n a) = foldl act t (replicate n a)

-- d) poziția după toate comenzile
getPizza :: Turtle -> [Command] -> (Int, Int)
getPizza t cs = pozitie
  where Turtle pozitie _ = foldl run t cs

-- f) o singură comandă echivalentă cu toată lista
agrega :: [Command] -> Command
agrega = foldr (\c acc -> Do (Seq c acc)) Wait
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1a" (ePortocalaDeSicilia (Portocala "Moro" 12) && not (ePortocalaDeSicilia (Mar "Ionatan" True)))
  check "1b" (nrFeliiSicilia listaFructe == 52)
  check "1c" (nrMereViermi listaFructe == 2)
  check "2b" (map vorbeste [Pisica "Miti", Caine "Rex" "Husky"] == ["Meow!", "Woof!"])
  check "2c" (rasa (Caine "Rex" "Husky") == Just "Husky" && rasa (Pisica "Miti") == Nothing)
  check "3a" (not (verifica (M[L[1,2,3], L[4,5], L[2,3,6,8], L[8,5,3]]) 10) && verifica (M[L[2,20,3], L[4,21], L[2,3,6,8,6], L[8,5,3,9]]) 25)
  check "3b" (doarPozN (M [L[1,2,3], L[4,5], L[2,3,6,8], L[8,5,3]]) 3 && not (doarPozN (M [L[1,2,-3], L[4,5], L[2,3,6,8], L[8,5,3]]) 3))
  check "3c" (not (corect (M[L[1,2,3], L[4,5], L[2,3,6,8], L[8,5,3]])) && corect (M[L[1,2,3], L[4,5,8], L[3,6,8], L[8,5,3]]))
  let cs = [Repeat 2 Turn, Repeat 3 Step, Wait, Do Turn, Do Step]
      t0 = Turtle (0, 0) N
  check "4d" (getPizza t0 cs == (4, -1))
  check "4f" (run t0 (agrega cs) == foldl run t0 cs)
