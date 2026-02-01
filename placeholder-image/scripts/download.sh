#!/bin/bash

# Placeholder Image Downloader
# Downloads random images from picsum.photos (Lorem Picsum)

set -e

# Defaults
COUNT=1
WIDTH=800
HEIGHT=600
GRAYSCALE=""
BLUR=""
OUTPUT="."

# Parse arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        --size)
            # Parse WxH format
            WIDTH=$(echo "$2" | cut -d'x' -f1)
            HEIGHT=$(echo "$2" | cut -d'x' -f2)
            shift 2
            ;;
        --hd)
            WIDTH=1280; HEIGHT=720
            shift
            ;;
        --fhd|--1080p)
            WIDTH=1920; HEIGHT=1080
            shift
            ;;
        --2k)
            WIDTH=2560; HEIGHT=1440
            shift
            ;;
        --4k)
            WIDTH=3840; HEIGHT=2160
            shift
            ;;
        --5k|--max)
            WIDTH=5000; HEIGHT=5000
            shift
            ;;
        --grayscale)
            GRAYSCALE="1"
            shift
            ;;
        --blur)
            BLUR="$2"
            shift 2
            ;;
        --output)
            OUTPUT="$2"
            shift 2
            ;;
        *)
            if [[ $1 =~ ^[0-9]+$ ]]; then
                COUNT=$1
            fi
            shift
            ;;
    esac
done

# Create output directory if it doesn't exist
mkdir -p "$OUTPUT"

# Download images
TIMESTAMP=$(date +%s)
DOWNLOADED=()

for i in $(seq 1 $COUNT); do
    FILENAME="placeholder-${TIMESTAMP}-${i}.jpg"
    FILEPATH="${OUTPUT}/${FILENAME}"

    # Build URL using picsum.photos
    # Use random seed to get different images each time
    SEED="${TIMESTAMP}${i}"
    URL="https://picsum.photos/seed/${SEED}/${WIDTH}/${HEIGHT}"

    # Add grayscale if requested
    if [[ -n "$GRAYSCALE" ]]; then
        URL="${URL}?grayscale"
    fi

    # Add blur if requested (1-10)
    if [[ -n "$BLUR" ]]; then
        if [[ -n "$GRAYSCALE" ]]; then
            URL="${URL}&blur=${BLUR}"
        else
            URL="${URL}?blur=${BLUR}"
        fi
    fi

    # Download with curl (follow redirects, silent with progress)
    if curl -L -s -o "$FILEPATH" "$URL"; then
        DOWNLOADED+=("$FILEPATH")
        echo "Downloaded: $FILEPATH"
    else
        echo "Failed to download image $i" >&2
    fi

    # Small delay to avoid rate limiting
    if [[ $i -lt $COUNT ]]; then
        sleep 0.3
    fi
done

echo ""
echo "Downloaded ${#DOWNLOADED[@]} image(s) to ${OUTPUT}"
