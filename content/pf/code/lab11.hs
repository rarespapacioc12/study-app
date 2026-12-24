module Main where

-- #region identityPair
newtype Identity a = Identity a deriving (Show, Eq)
data Pair a = Pair a a          deriving (Show, Eq)

instance Functor Identity where
  fmap f (Identity x) = Identity (f x)

instance Functor Pair where
  fmap f (Pair x y) = Pair (f x) (f y)
-- #endregion

-- #region ultimul
data Constant a b = Constant b   deriving (Show, Eq)
data Two a b      = Two a b      deriving (Show, Eq)
data Three a b c  = Three a b c  deriving (Show, Eq)
data Four a b c d = Four a b c d deriving (Show, Eq)

instance Functor (Constant a) where
  fmap f (Constant y) = Constant (f y)

instance Functor (Two a) where
  fmap f (Two x y) = Two x (f y)

instance Functor (Three a b) where
  fmap f (Three x y z) = Three x y (f z)

instance Functor (Four a b c) where
  fmap f (Four x y z t) = Four x y z (f t)
-- #endregion

-- #region repetat
data Three' a b = Three' a b b   deriving (Show, Eq)
data Four'' a b = Four'' a a a b deriving (Show, Eq)

instance Functor (Three' a) where
  fmap f (Three' x y z) = Three' x (f y) (f z)

instance Functor (Four'' a) where
  fmap f (Four'' x y z t) = Four'' x y z (f t)
-- #endregion

-- #region quant
data Quant a b = Finance | Desk a | Bloor b deriving (Show, Eq)

instance Functor (Quant a) where
  fmap _ Finance   = Finance
  fmap _ (Desk x)  = Desk x
  fmap f (Bloor y) = Bloor (f y)
-- #endregion

-- #region lift
data LiftItOut f a = LiftItOut (f a)
data Parappa f g a = DaWrappa (f a) (g a)

instance Functor f => Functor (LiftItOut f) where
  fmap h (LiftItOut fa) = LiftItOut (fmap h fa)

instance (Functor f, Functor g) => Functor (Parappa f g) where
  fmap h (DaWrappa fa ga) = DaWrappa (fmap h fa) (fmap h ga)
-- #endregion

-- #region ignore
data IgnoreOne f g a b = IgnoringSomething (f a) (g b)
data Notorious g o a t = Notorious (g o) (g a) (g t)

instance Functor g => Functor (IgnoreOne f g a) where
  fmap h (IgnoringSomething fa gb) = IgnoringSomething fa (fmap h gb)

instance Functor g => Functor (Notorious g o a) where
  fmap h (Notorious go ga gt) = Notorious go ga (fmap h gt)
-- #endregion

-- #region goat
data GoatLord a
  = NoGoat
  | OneGoat a
  | MoreGoats (GoatLord a) (GoatLord a) (GoatLord a)
  deriving (Show, Eq)

instance Functor GoatLord where
  fmap _ NoGoat            = NoGoat
  fmap f (OneGoat x)       = OneGoat (f x)
  fmap f (MoreGoats a b c) = MoreGoats (fmap f a) (fmap f b) (fmap f c)
-- #endregion

-- #region talk
data TalkToMe a
  = Halt
  | Print String a
  | Read (String -> a)

instance Functor TalkToMe where
  fmap _ Halt        = Halt
  fmap f (Print s x) = Print s (f x)
  fmap f (Read g)    = Read (f . g)
-- #endregion

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

legi :: (Functor f, Eq (f Int)) => f Int -> Bool
legi x = fmap id x == x && fmap ((+1) . (*2)) x == (fmap (+1) . fmap (*2)) x

main :: IO ()
main = do
  check "1" (legi (Identity 3) && legi (Pair 1 2) && fmap (*2) (Pair 1 2) == Pair 2 4)
  check "2" (legi (Constant 1 :: Constant Char Int) && legi (Two 'a' 1) && legi (Three 'a' 'b' 1) && legi (Four 'a' 'b' 'c' 1))
  check "3" (legi (Three' 'a' 1 2) && legi (Four'' 'a' 'b' 'c' 1) && fmap (+1) (Three' 'a' 1 2) == Three' 'a' 2 3)
  check "4" (all legi [Finance, Desk 'x', Bloor 4])
  let LiftItOut m = fmap (+1) (LiftItOut (Just 1))
      DaWrappa l r = fmap (+1) (DaWrappa [1,2] (Just 3))
  check "5" (m == Just 2 && l == [2,3] && r == Just 4)
  let IgnoringSomething a b = fmap (+1) (IgnoringSomething "ab" [1])
      Notorious x y z = fmap succ (Notorious "a" "b" "c")

  check "6" (a == "ab" && b == [2] && (x, y, z) == ("a", "b", "d"))
  check "7" (legi (MoreGoats NoGoat (OneGoat 1) (MoreGoats (OneGoat 2) NoGoat NoGoat)))
  let Read h = fmap (++ "!") (Read id)
      Print s v = fmap (+1) (Print "text" 1)
  check "8" (h "buna" == "buna!" && s == "text" && v == 2)
