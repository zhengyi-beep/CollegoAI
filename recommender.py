
def generate_learning_path(stage, goal):
    path = []
    if stage == "大一":
        path.append("C语言+英语基础")
    if "专升本" in goal:
        path.append("准备高数+英语")
    return path
