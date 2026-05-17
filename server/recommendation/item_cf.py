"""
物品协同过滤：课程类型匹配度 + 课程共选频次相似度（余弦相似度）
"""
from collections import defaultdict
from django.db.models import Count

from courses.models import DbCourse
from progress.models import DbLearningRecord


def _cosine_sim(vec_a, vec_b):
    """余弦相似度: (A·B) / (||A|| * ||B||)"""
    if not vec_a or not vec_b:
        return 0.0
    common = set(vec_a) & set(vec_b)
    if not common:
        return 0.0
    dot = sum(vec_a.get(u, 0) * vec_b.get(u, 0) for u in common)
    norm_a = sum(x * x for x in vec_a.values()) ** 0.5
    norm_b = sum(x * x for x in vec_b.values()) ** 0.5
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return dot / (norm_a * norm_b)


def _build_course_user_matrix():
    """构建课程-用户矩阵：选课/学习记录作为交互，值为 1 或加权（如 progress）"""
    records = DbLearningRecord.objects.values_list("course_id", "user_id", "progress_percent")
    course_users = defaultdict(dict)  # course_id -> { user_id: weight }
    for cid, uid, progress in records:
        # 用 1 + progress/100 作为权重，或简单用 1
        course_users[cid][uid] = 1 + (progress / 100.0)
    return course_users


def _course_type_match(course_a, course_b):
    """课程类型匹配度：同类型 1，否则 0"""
    if course_a.type_id == course_b.type_id:
        return 1.0
    return 0.0


def get_recommendations_for_user(user_id, top_n=10):
    """
    对用户 user_id 做物品协同过滤推荐：
    1. 取该用户已选课程
    2. 基于共选频次计算与其它课程的相似度（余弦）
    3. 结合课程类型匹配度加权
    4. 排序后去重、排除已选，返回 top_n 课程 ID 列表
    """
    course_user_matrix = _build_course_user_matrix()
    if not course_user_matrix:
        # 无任何选课数据时返回热门课程
        return list(DbCourse.objects.values_list("id", flat=True)[:top_n])

    # 用户已选课程及对应向量
    user_course_ids = [
        r["course_id"]
        for r in DbLearningRecord.objects.filter(user_id=user_id).values("course_id")
    ]
    if not user_course_ids:
        # 无选课则按热度返回
        return list(
            DbCourse.objects.annotate(c=Count("dblearningrecord_set"))
            .order_by("-c")
            .values_list("id", flat=True)[:top_n]
        )

    # 所有有选课记录的课程
    all_course_ids = set(course_user_matrix.keys())
    candidates = all_course_ids - set(user_course_ids)

    # 课程类型缓存
    courses_by_id = {c.id: c for c in DbCourse.objects.select_related("type").filter(id__in=all_course_ids)}

    scored = []
    type_weight = 0.2
    sim_weight = 0.8

    for cand_id in candidates:
        cand_vec = course_user_matrix.get(cand_id, {})
        if not cand_vec:
            continue
        sim_sum = 0.0
        type_sum = 0.0
        n = 0
        for uc_id in user_course_ids:
            uc_vec = course_user_matrix.get(uc_id, {})
            if not uc_vec:
                continue
            sim = _cosine_sim(uc_vec, cand_vec)
            sim_sum += sim
            cand_course = courses_by_id.get(cand_id)
            uc_course = courses_by_id.get(uc_id)
            if cand_course and uc_course:
                type_sum += _course_type_match(cand_course, uc_course)
            n += 1
        if n == 0:
            continue
        avg_sim = sim_sum / n
        avg_type = type_sum / n
        score = sim_weight * avg_sim + type_weight * avg_type
        scored.append((cand_id, score))

    scored.sort(key=lambda x: -x[1])
    return [cid for cid, _ in scored[:top_n]]
