from datetime import datetime

# In-memory mock projects matching the UI screenshot
MOCK_PROJECTS = [
    {
        "id": 1,
        "owner_user_id": 1,
        "title": "광해 왕이 된 남자",
        "genre": "드라마",
        "platform": "영화",
        "logline": "조선 광해군 8년, 독살 위기에 놓인 왕을 대신하여 가짜 왕 노릇을 하게 된 천민 하선 이야기",
        "synopsis": "왕위를 둘러싼 권력 다툼 속에서 천민이 진짜 왕이 되어가는 휴먼 드라마",
        "status": "closed",  # 캐스팅 완료 (완료됨)
        "total_character_count": 5,
        "casting_progress_percent": 100,
        "poster_image_url": "https://example.com/posters/gwanghae.jpg",
        "created_at": datetime(2026, 6, 1, 12, 0, 0),
        "updated_at": None
    },
    {
        "id": 2,
        "owner_user_id": 1,
        "title": "광해 왕이 된 남자",
        "genre": "드라마",
        "platform": "OTT",
        "logline": "조선 광해군 8년, 가짜 왕 노릇을 하게 된 천민 하선 이야기",
        "synopsis": "시놉시스가 적혔을 때",
        "status": "recruiting",  # 진행중
        "total_character_count": 5,
        "casting_progress_percent": 32,
        "poster_image_url": "https://example.com/posters/gwanghae.jpg",
        "created_at": datetime(2026, 6, 2, 12, 0, 0),
        "updated_at": None
    },
    {
        "id": 3,
        "owner_user_id": 1,
        "title": "광해 왕이 된 남자",
        "genre": "드라마",
        "platform": "TV/방송",
        "logline": "가짜 왕이 진짜 왕이 되어가는 궁중 비사",
        "synopsis": "기획중인 이야기",
        "status": "planning",  # 기획중
        "total_character_count": 0,  # 0명으로 설정 (캐릭터 설정_default 화면용)
        "casting_progress_percent": 0,  # 0%로 설정하여 기획중을 의미하도록 처리
        "poster_image_url": "https://example.com/posters/gwanghae.jpg",
        "created_at": datetime(2026, 6, 3, 12, 0, 0),
        "updated_at": None
    }
]

# In-memory mock characters matching the UI screenshot
MOCK_CHARACTERS = [
    # Project 1 Characters (Total 5, all cast_completed)
    {
        "id": 1,
        "project_id": 1,
        "name": "하선",
        "age_range": "20대",
        "gender": "남성",
        "description": "광대를 흉내내다 가짜 왕이 되는 인물",
        "keyword_tags": ["익살스러움", "기개"],
        "status": "cast_completed",
        "created_at": datetime(2026, 6, 1, 12, 5, 0)
    },
    {
        "id": 2,
        "project_id": 1,
        "name": "광해",
        "age_range": "30대",
        "gender": "남성",
        "description": "독살 위기에 놓여 난폭해진 왕",
        "keyword_tags": ["냉철함", "권위적"],
        "status": "cast_completed",
        "created_at": datetime(2026, 6, 1, 12, 6, 0)
    },
    {
        "id": 3,
        "project_id": 1,
        "name": "허균",
        "age_range": "40대",
        "gender": "남성",
        "description": "가짜 왕 노릇을 지시한 도승지",
        "keyword_tags": ["영리함", "신중함"],
        "status": "cast_completed",
        "created_at": datetime(2026, 6, 1, 12, 7, 0)
    },
    {
        "id": 4,
        "project_id": 1,
        "name": "중전 유씨",
        "age_range": "20대",
        "gender": "여성",
        "description": "음모의 중심에서 슬픔을 간직한 인물",
        "keyword_tags": ["우아함", "단호함"],
        "status": "cast_completed",
        "created_at": datetime(2026, 6, 1, 12, 8, 0)
    },
    {
        "id": 5,
        "project_id": 1,
        "name": "조내관",
        "age_range": "50대",
        "gender": "남성",
        "description": "하선의 비밀을 알고 묵묵히 돕는 내관",
        "keyword_tags": ["충직함", "차분함"],
        "status": "cast_completed",
        "created_at": datetime(2026, 6, 1, 12, 9, 0)
    },
    
    # Project 2 Characters (Total 5, 1 cast_completed, 4 recruiting)
    {
        "id": 6,
        "project_id": 2,
        "name": "김철수",
        "age_range": "20대",
        "gender": "남성",
        "description": "겉으로는 차가워 보이지만 속은 따뜻한 인물",
        "keyword_tags": ["차분함", "유머러스"],
        "status": "cast_completed",
        "created_at": datetime(2026, 6, 2, 12, 5, 0)
    },
    {
        "id": 7,
        "project_id": 2,
        "name": "이영희",
        "age_range": "20대",
        "gender": "여성",
        "description": "김철수를 돕는 활달한 성격의 캐릭터",
        "keyword_tags": ["리더십", "괴짜"],
        "status": "recruiting",
        "created_at": datetime(2026, 6, 2, 12, 6, 0)
    },
    {
        "id": 8,
        "project_id": 2,
        "name": "박실장",
        "age_range": "30대",
        "gender": "남성",
        "description": "철저히 이익을 쫓는 냉철한 실장",
        "keyword_tags": ["냉철함", "신중함"],
        "status": "recruiting",
        "created_at": datetime(2026, 6, 2, 12, 7, 0)
    },
    {
        "id": 9,
        "project_id": 2,
        "name": "최비서",
        "age_range": "20대",
        "gender": "여성",
        "description": "사무적이지만 비밀을 쥐고 있는 비서",
        "keyword_tags": ["차분함"],
        "status": "recruiting",
        "created_at": datetime(2026, 6, 2, 12, 8, 0)
    },
    {
        "id": 10,
        "project_id": 2,
        "name": "홍길동",
        "age_range": "40대",
        "gender": "남성",
        "description": "사건의 실마리를 쥐고 도망다니는 의문의 사나이",
        "keyword_tags": ["괴짜", "리더십"],
        "status": "recruiting",
        "created_at": datetime(2026, 6, 2, 12, 9, 0)
    }
    # Project 3 has 0 characters initially
]

def resolve_project_status(p: dict) -> dict:
    """
    캐스팅 진행도(%)에 따라 프로젝트 상태를 동적으로 판단합니다.
    - 0%인 경우: 'planning' (기획중)
    - 1% ~ 99%인 경우: 'recruiting' (진행중)
    - 100%인 경우: 'closed' (완료됨)
    """
    progress = p.get("casting_progress_percent", 0)
    if progress == 100:
        p["status"] = "closed"
    elif 0 < progress < 100:
        p["status"] = "recruiting"
    else:
        p["status"] = "planning"
        
    # 캐릭터 개수도 현재 가상 DB 기준으로 동적 업데이트
    p["total_character_count"] = len([c for c in MOCK_CHARACTERS if c["project_id"] == p["id"]])
    return p
