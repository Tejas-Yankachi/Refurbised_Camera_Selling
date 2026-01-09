from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import ContactForm, PuzzleLoginForm, RegisterForm
from .models import Camera


def _sample_cameras():
    # Sample data to keep the UI lively even before real data exists.
    return [
        {
            "name": "Strome X1 Pro",
            "slug": "strome-x1-pro",
            "price": 1999.00,
            "short_description": "Flagship mirrorless with AI-tracking autofocus.",
            "hero_image": "https://images.unsplash.com/photo-1519183071298-a2962eadcdb2",
            "description": "Shot on Unsplash: urban night portrait with neon bokeh showcasing low-light performance.",
            "highlight": "8K/60, carbon fiber shell",
            "rating": 4.9,
        },
        {
            "name": "Strome Trailhawk",
            "slug": "strome-trailhawk",
            "price": 1299.00,
            "short_description": "Weather-sealed hybrid built for outdoor storytelling.",
            "hero_image": "https://images.unsplash.com/photo-1504215680853-026ed2a45def",
            "description": "Shot on Unsplash: rugged mountain lake scene highlighting dynamic range and detail.",
            "highlight": "Dual native ISO, 16-stop DR",
            "rating": 4.8,
        },
        {
            "name": "Strome Pulse Mini",
            "slug": "strome-pulse-mini",
            "price": 899.00,
            "short_description": "Pocket camera with cinematic color and tilt screen.",
            "hero_image": "https://images.unsplash.com/photo-1489515217757-5fd1be406fef",
            "description": "Shot on Unsplash: street candid with shallow depth of field and crisp primes.",
            "highlight": "120fps FHD, crystal prime lens",
            "rating": 4.7,
        },
        {
            "name": "Strome Aurora FX",
            "slug": "strome-aurora-fx",
            "price": 2499.00,
            "short_description": "Studio-grade cinema body with active cooling and ND stack.",
            "hero_image": "https://images.unsplash.com/photo-1508896694512-1eade5586793",
            "description": "Shot on Unsplash: studio product shot with controlled highlights and soft roll-off.",
            "highlight": "6-stop eND, 12-bit RAW",
            "rating": 4.95,
        },
        {
            "name": "Strome Falcon Air",
            "slug": "strome-falcon-air",
            "price": 1599.00,
            "short_description": "Lightweight aerial-ready cam with gyro horizon lock.",
            "hero_image": "https://images.unsplash.com/photo-1421809313281-48f03fa45e9f",
            "description": "Shot on Unsplash: aerial coastline showing horizon lock and stabilized motion.",
            "highlight": "Gyro lock, sky-grade seals",
            "rating": 4.85,
        },
        {
            "name": "Strome Midnight S",
            "slug": "strome-midnight-s",
            "price": 1399.00,
            "short_description": "Low-light beast with stacked sensor and dual gain amps.",
            "hero_image": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee",
            "description": "Shot on Unsplash: twilight cityscape revealing stacked sensor shadow recovery.",
            "highlight": "1.0 lux, stacked CMOS",
            "rating": 4.88,
        },
        {
            "name": "Strome Atlas 360",
            "slug": "strome-atlas-360",
            "price": 1699.00,
            "short_description": "Immersive 360° capture with seamless stitching and horizon lock.",
            "hero_image": "https://images.unsplash.com/photo-1489515217757-5fd1be406fef?auto=format&fit=crop&w=1200&q=80",
            "description": "Shot on Unsplash: immersive street panorama demonstrating 360 capture clarity.",
            "highlight": "360 capture, horizon lock",
            "rating": 4.82,
        },
        {
            "name": "Strome Vertex Cine",
            "slug": "strome-vertex-cine",
            "price": 2799.00,
            "short_description": "Cinema rig with PL mount support and internal ProRes RAW.",
            "hero_image": "https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=1200&q=80",
            "description": "Shot on Unsplash: cinematic portrait with soft roll-off and fine color separation.",
            "highlight": "PL mount, ProRes RAW",
            "rating": 4.93,
        },
        {
            "name": "Strome Drift Pocket",
            "slug": "strome-drift-pocket",
            "price": 749.00,
            "short_description": "Ultra-compact vlogging cam with gimbal-free stabilization.",
            "hero_image": "https://images.unsplash.com/photo-1526170375885-4d8ecf77b99f?auto=format&fit=crop&w=1200&q=80",
            "description": "Shot on Unsplash: handheld vlog frame with flow stabilization and rich color.",
            "highlight": "Flow-stab, flip screen",
            "rating": 4.65,
        },
        {
            "name": "Strome Summit Pro",
            "slug": "strome-summit-pro",
            "price": 1899.00,
            "short_description": "Expedition-ready body with frost guard and glove-friendly dials.",
            "hero_image": "https://images.unsplash.com/photo-1452587925148-ce544e77e70d?auto=format&fit=crop&w=1200&q=80",
            "description": "Shot on Unsplash: alpine sunrise showing frost performance and dynamic range.",
            "highlight": "-30°C rated, glove dials",
            "rating": 4.86,
        },
        {
            "name": "Strome Ember LT",
            "slug": "strome-ember-lt",
            "price": 1199.00,
            "short_description": "Lightweight hybrid with fast stacked sensor for sports.",
            "hero_image": "https://images.unsplash.com/photo-1440404653325-ab127d49abc1?auto=format&fit=crop&w=1200&q=80",
            "description": "Shot on Unsplash: sports action frame highlighting fast readout and motion freeze.",
            "highlight": "1/8000s readout, 20fps",
            "rating": 4.77,
        },
    ]


def _camera_from_db_or_sample(slug: str):
    cam = Camera.objects.filter(slug=slug).first()
    if cam:
        return {
            "name": cam.name,
            "slug": cam.slug,
            "price": cam.price,
            "short_description": cam.short_description,
            "hero_image": cam.hero_image,
            "highlight": cam.highlight,
            "rating": cam.rating,
            "description": cam.short_description,
        }
    for sample in _sample_cameras():
        if sample["slug"] == slug:
            return sample
    return None


def home(request):
    cameras = list(Camera.objects.all()[:3])
    if not cameras:
        cameras = _sample_cameras()
    return render(request, "demoapp/home.html", {"cameras": cameras})


def gallery(request):
    cameras = list(Camera.objects.all())
    if not cameras:
        cameras = _sample_cameras()
    return render(request, "demoapp/gallery.html", {"cameras": cameras})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(
                request,
                "demoapp/contact.html",
                {"form": ContactForm(), "success": True},
            )
    else:
        form = ContactForm()
    return render(request, "demoapp/contact.html", {"form": form})


def puzzle_login(request):
    if request.method == "POST":
        form = PuzzleLoginForm(request.POST)
        if form.is_valid():
            messages.success(request, "Access granted. Welcome back to Strome Studio.")
            return redirect("demoapp:home")
    else:
        form = PuzzleLoginForm()
    return render(
        request,
        "demoapp/login.html",
        {
            "form": form,
        },
    )


def camera_detail(request, slug):
    camera = _camera_from_db_or_sample(slug)
    if not camera:
        return render(request, "demoapp/detail.html", {"not_found": True}, status=404)
    return render(request, "demoapp/detail.html", {"camera": camera})


def register(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created. Please log in.")
            return redirect("demoapp:login")
    else:
        form = RegisterForm()
    return render(
        request,
        "demoapp/register.html",
        {
            "form": form,
        },
    )
