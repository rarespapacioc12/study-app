module Main where

-- #region clasa
class Collection c where
  empty     :: c key value
  singleton :: key -> value -> c key value
  insert    :: Ord key => key -> value -> c key value -> c key value
  clookup   :: Ord key => key -> c key value -> Maybe value
  delete    :: Ord key => key -> c key value -> c key value
  toList    :: c key value -> [(key, value)]

  keys :: c key value -> [key]
  keys c = map fst (toList c)

  values :: c key value -> [value]
  values c = map snd (toList c)

  fromList :: Ord key => [(key, value)] -> c key value
  fromList = foldl (\c (k, v) -> insert k v c) empty
-- #endregion

-- #region pairList
newtype PairList k v
  = PairList { getPairList :: [(k, v)] }

instance Collection PairList where
  empty         = PairList []
  singleton k v = PairList [(k, v)]
  insert k v c  = PairList ((k, v) : getPairList (delete k c))
  clookup k     = lookup k . getPairList
  delete k (PairList kvs) = PairList (filter ((/= k) . fst) kvs)
  toList        = getPairList
-- #endregion

-- #region searchTree
data SearchTree key value
  = Empty
  | BNode
      (SearchTree key value)   -- chei mai mici
      key
      (Maybe value)            -- Nothing = nod marcat ca șters
      (SearchTree key value)   -- chei mai mari

instance Collection SearchTree where
  empty         = Empty
  singleton k v = BNode Empty k (Just v) Empty

  insert k v Empty = singleton k v
  insert k v (BNode l k' v' r)
    | k < k'    = BNode (insert k v l) k' v' r
    | k > k'    = BNode l k' v' (insert k v r)
    | otherwise = BNode l k (Just v) r

  clookup _ Empty = Nothing
  clookup k (BNode l k' v r)
    | k < k'    = clookup k l
    | k > k'    = clookup k r
    | otherwise = v

  delete _ Empty = Empty
  delete k (BNode l k' v r)
    | k < k'    = BNode (delete k l) k' v r
    | k > k'    = BNode l k' v (delete k r)
    | otherwise = BNode l k' Nothing r

  toList Empty = []
  toList (BNode l k v r) = toList l ++ [ (k, x) | Just x <- [v] ] ++ toList r
-- #endregion

-- #region balance
balance :: SearchTree key value -> SearchTree key value
balance = construieste . toList
  where
    construieste []  = Empty
    construieste kvs =
      let (st, (k, v) : dr) = splitAt (length kvs `div` 2) kvs
      in BNode (construieste st) k (Just v) (construieste dr)
-- #endregion

inaltime :: SearchTree k v -> Int
inaltime Empty = 0
inaltime (BNode l _ _ r) = 1 + max (inaltime l) (inaltime r)

testeaza :: Collection c => c Int String -> Bool
testeaza vid =
  let c = insert 1 "unu" (insert 3 "trei" (insert 2 "doi" vid))
  in clookup 3 c == Just "trei"
     && clookup 9 c == Nothing
     && clookup 2 (delete 2 c) == Nothing
     && length (keys (delete 2 c)) == 2
     && clookup 1 (insert 1 "UNU" c) == Just "UNU"
     && length (values (insert 1 "UNU" c)) == 3

check :: String -> Bool -> IO ()
check nume ok = putStrLn ((if ok then "ok   " else "FAIL ") ++ nume)

main :: IO ()
main = do
  check "1" (keys (fromList [(2,"b"),(1,"a")] :: SearchTree Int String) == [1,2] && values (fromList [(1,"a"),(1,"b")] :: PairList Int String) == ["b"])
  check "2" (testeaza (empty :: PairList Int String))
  check "3" (testeaza (empty :: SearchTree Int String))
  let t = fromList [(i, show i) | i <- [1..15]] :: SearchTree Int String
  check "extra" (inaltime t == 15 && inaltime (balance t) == 4 && toList (balance t) == toList t)
