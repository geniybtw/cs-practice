def count_by_extension(paths: list[str]) -> dict[str, int]:
    ans = {}
    for parts in paths:
        parts = parts.strip().lower().split('/')[-1].split('.')
        if len(parts) > 1 and parts[0] != "":
            ext = parts[-1]
        else:
            ext = ""
        ans[ext] = ans.get(ext,0) + 1
    return ans
def deepest_path(paths: list[str]) -> str:
    m = 0
    ans = ""
    for path in paths:
        count = path.strip().split('/')
        name = path
        if m == len(count):
            ans = min(name, ans)
        elif m < len(count):
            ans = name
            m = len(count)
    return ans
def human_size(n_bytes: int) -> str:
    count = 0
    ed = ['Б','КБ','МБ','ГБ','ТБ']
    ans = str(n_bytes) + ' Б'
    while n_bytes >= 1024 and count < 4:
        count += 1
        n_bytes /= 1024
        ans = str(round(n_bytes, 1)) + " " + ed[count]
    return ans
        
        
