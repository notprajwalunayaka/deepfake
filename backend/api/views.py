from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from PIL import Image
from transformers import pipeline
import json

# =========================
# 🤖 LOAD MODEL (ONLY ONCE)
# =========================
classifier = pipeline(
    "image-classification",
    model="./Deepfake-Detection-Exp-02-22",  # correct path
    device=-1  # CPU
)

# =========================
# 🔐 REGISTER USER
# =========================
from .models import UserRegister

@csrf_exempt
def register(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            username = data.get("username")
            email = data.get("email")
            password = data.get("password")

            if not username or not email or not password:
                return JsonResponse({"error": "All fields required"}, status=400)

            UserRegister.objects.create(
                username=username,
                email=email,
                password=password
            )

            return JsonResponse({"message": "User registered successfully"})

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"message": "Use POST method"}, status=200)


# =========================
# 🔑 LOGIN USER
# =========================
@csrf_exempt
def login(request):
    if request.method == "POST":
        try:
            data = json.loads(request.body)

            email = data.get("email")
            password = data.get("password")

            user = UserRegister.objects.filter(email=email, password=password).first()

            if user:
                return JsonResponse({"message": "Login successful"})
            else:
                return JsonResponse({"error": "Invalid credentials"}, status=400)

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    return JsonResponse({"message": "Use POST method"}, status=200)


# =========================
# 🤖 DEEPFAKE PREDICTION
# =========================
@csrf_exempt
def predict(request):
    if request.method == "POST":
        try:
            image = request.FILES.get("image")

            if not image:
                return JsonResponse({"error": "No image uploaded"}, status=400)

            # Open image
            img = Image.open(image).convert("RGB")

            # Run model
            result = classifier(img)

            label = result[0]["label"]
            confidence = float(result[0]["score"])

            return JsonResponse({
                "result": label,
                "confidence": round(confidence, 4)
            })

        except Exception as e:
            return JsonResponse({"error": str(e)}, status=500)

    # ✅ Handles browser GET request
    return JsonResponse({"message": "Use POST method with image"}, status=200)