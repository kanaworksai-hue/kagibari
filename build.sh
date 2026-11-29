#!/bin/sh
# SPDX-FileCopyrightText: 2026 東京AI映像合同会社 (Tokyo AI Visuals LLC)
# SPDX-License-Identifier: GPL-3.0-or-later
# Build the installable extension zip into dist/ (needs Blender 5.0+ on PATH or BLENDER env var)
set -e
cd "$(dirname "$0")"
BLENDER="${BLENDER:-blender}"
mkdir -p dist
"$BLENDER" --factory-startup --command extension validate kagibari
"$BLENDER" --factory-startup --command extension build --source-dir kagibari --output-dir dist
