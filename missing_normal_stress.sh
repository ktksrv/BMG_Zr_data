#!/bin/bash

# Loop over Latest_shear_0 ... Latest_shear_7
for shear in Latest_shear_{0..7}; do
    echo "▶ Checking $shear"

    clusters_dir="$shear/Clusters"
    output_file="$shear/missing_normal_stress.txt"

    # Skip if Clusters directory does not exist
    if [ ! -d "$clusters_dir" ]; then
        echo "  ⚠ Clusters directory not found, skipping"
        continue
    fi

    # Clear old output
    > "$output_file"

    found_missing=false

    # Loop over cluster_* directories
    find "$clusters_dir" -type d -name "cluster_*" | while read -r d; do

        # Check for Normal_stress* files
        if ! ls "$d"/Normal_stress* >/dev/null 2>&1; then
            atomsize=$(basename "$(dirname "$d")" | sed 's/_cluster//')
            clusterno=$(basename "$d" | sed 's/cluster_//')

            # 👉 PRINT to terminal
            echo "$shear : $atomsize $clusterno"

            # 👉 SAVE to file
            echo "$atomsize $clusterno" >> "$output_file"
        fi

    done

    # Sort + report
    if [ -s "$output_file" ]; then
        sort -n -k1,1 -k2,2 -o "$output_file" "$output_file"
        echo "  ❌ Missing Normal_stress files found"
    else
        echo "✔ No missing Normal_stress files" > "$output_file"
        echo "  ✔ All Normal_stress files present"
    fi
done
