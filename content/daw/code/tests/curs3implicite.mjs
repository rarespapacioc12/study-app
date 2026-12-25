export default async ({ w, egal }) => {
  for (const [u, s] of [['/', 404], ['/Home', 404], ['/Home/Index/5', 404], ['/Home/Index', 200], ['/Students/Index', 200]]) egal(u, (await w.get(u)).status, s)
}
