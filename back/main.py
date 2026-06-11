from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import random

app = FastAPI(title="Travel Recommender API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 여행지 데이터: 각 여행지마다 조건 태그 포함
DESTINATIONS = [
    {
        "name": "발리, 인도네시아",
        "description": "열대 자연과 힐링의 천국. 아름다운 해변과 사원이 가득합니다.",
        "budget": ["저예산", "중간"],
        "duration": ["4~7일", "1주 이상"],
        "activity": ["자연/휴양", "액티비티"],
        "companion": ["커플", "친구", "혼자"],
        "emoji": "🌴",
    },
    {
        "name": "도쿄, 일본",
        "description": "최첨단 도시 문화와 전통이 공존하는 도시. 음식과 쇼핑의 천국.",
        "budget": ["중간", "넉넉"],
        "duration": ["1~3일", "4~7일"],
        "activity": ["도시/문화", "음식/쇼핑"],
        "companion": ["커플", "친구", "혼자", "가족"],
        "emoji": "🗼",
    },
    {
        "name": "파리, 프랑스",
        "description": "예술과 낭만의 도시. 에펠탑, 루브르, 프렌치 요리가 기다립니다.",
        "budget": ["넉넉"],
        "duration": ["4~7일", "1주 이상"],
        "activity": ["도시/문화", "음식/쇼핑"],
        "companion": ["커플", "친구"],
        "emoji": "🗺️",
    },
    {
        "name": "제주도, 한국",
        "description": "국내 여행의 보석. 자연경관, 해산물, 올레길이 매력적입니다.",
        "budget": ["저예산", "중간"],
        "duration": ["1~3일", "4~7일"],
        "activity": ["자연/휴양", "음식/쇼핑"],
        "companion": ["가족", "커플", "친구", "혼자"],
        "emoji": "🍊",
    },
    {
        "name": "방콕, 태국",
        "description": "저렴하고 활기찬 도시. 길거리 음식, 사원, 쇼핑몰의 도시.",
        "budget": ["저예산", "중간"],
        "duration": ["1~3일", "4~7일"],
        "activity": ["도시/문화", "음식/쇼핑"],
        "companion": ["친구", "혼자", "커플"],
        "emoji": "🛺",
    },
    {
        "name": "뉴질랜드",
        "description": "세계 최고의 자연 액티비티. 번지점프, 스카이다이빙, 트레킹.",
        "budget": ["넉넉"],
        "duration": ["1주 이상"],
        "activity": ["자연/휴양", "액티비티"],
        "companion": ["친구", "커플", "혼자"],
        "emoji": "🏔️",
    },
    {
        "name": "싱가포르",
        "description": "깔끔하고 안전한 아시아의 허브. 다양한 음식 문화와 현대 건축.",
        "budget": ["중간", "넉넉"],
        "duration": ["1~3일", "4~7일"],
        "activity": ["도시/문화", "음식/쇼핑"],
        "companion": ["가족", "커플", "친구"],
        "emoji": "🦁",
    },
    {
        "name": "코타키나발루, 말레이시아",
        "description": "맑은 바다와 다이빙의 천국. 가성비 좋은 열대 리조트.",
        "budget": ["저예산", "중간"],
        "duration": ["4~7일"],
        "activity": ["자연/휴양", "액티비티"],
        "companion": ["커플", "친구", "가족"],
        "emoji": "🐠",
    },
    {
        "name": "로마, 이탈리아",
        "description": "역사와 음식의 도시. 콜로세움, 파스타, 젤라또가 기다립니다.",
        "budget": ["넉넉"],
        "duration": ["4~7일", "1주 이상"],
        "activity": ["도시/문화", "음식/쇼핑"],
        "companion": ["커플", "친구", "가족"],
        "emoji": "🏛️",
    },
    {
        "name": "강릉/속초, 한국",
        "description": "국내 단기 여행의 정석. 바다, 커피거리, 신선한 해산물.",
        "budget": ["저예산"],
        "duration": ["1~3일"],
        "activity": ["자연/휴양", "음식/쇼핑"],
        "companion": ["커플", "친구", "혼자"],
        "emoji": "🌊",
    },
    {
        "name": "하와이, 미국",
        "description": "꿈의 휴양지. 서핑, 화산, 훌라댄스, 포케의 섬.",
        "budget": ["넉넉"],
        "duration": ["1주 이상"],
        "activity": ["자연/휴양", "액티비티"],
        "companion": ["커플", "가족", "친구"],
        "emoji": "🌺",
    },
    {
        "name": "베트남 다낭",
        "description": "가성비 최고의 해변 도시. 미케비치, 호이안 올드타운.",
        "budget": ["저예산", "중간"],
        "duration": ["4~7일"],
        "activity": ["자연/휴양", "음식/쇼핑"],
        "companion": ["커플", "친구", "가족"],
        "emoji": "🏖️",
    },
]


class RecommendRequest(BaseModel):
    budget: str        # 저예산 / 중간 / 넉넉
    duration: str      # 1~3일 / 4~7일 / 1주 이상
    activity: str      # 자연/휴양 / 도시/문화 / 음식/쇼핑 / 액티비티
    companion: str     # 혼자 / 커플 / 가족 / 친구


@app.get("/")
def root():
    return {"message": "Travel Recommender API is running 🌍"}


@app.post("/recommend")
def recommend(req: RecommendRequest):
    # 조건에 맞는 여행지 필터링
    matched = [
        d for d in DESTINATIONS
        if req.budget in d["budget"]
        and req.duration in d["duration"]
        and req.activity in d["activity"]
        and req.companion in d["companion"]
    ]

    # 조건 매칭이 없으면 조건을 하나씩 완화
    if not matched:
        matched = [
            d for d in DESTINATIONS
            if req.budget in d["budget"]
            and req.activity in d["activity"]
        ]

    # 그래도 없으면 전체에서 랜덤
    if not matched:
        matched = DESTINATIONS

    # 최대 3곳 랜덤 선택
    count = min(3, len(matched))
    selected = random.sample(matched, count)

    return {
        "input": {
            "budget": req.budget,
            "duration": req.duration,
            "activity": req.activity,
            "companion": req.companion,
        },
        "recommendations": [
            {
                "name": d["name"],
                "description": d["description"],
                "emoji": d["emoji"],
            }
            for d in selected
        ],
        "total_matched": len(matched),
    }
