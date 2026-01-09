#!/usr/bin/env python3
"""
Database Restructuring Script

Fixes all issues from the database roast:
- Merges historical_gpu_counts into cluster_snapshots
- Extracts PPAs and observations from insights junk drawer
- Normalizes customer_products from JSON string
- Adds bottleneck_history for evolution tracking
- Fixes date formats, column names, and constraints
"""

import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).parent.parent / "data" / "ai_infra.db"

# Name mapping: historical_gpu_counts.cluster_name -> clusters.id
NAME_MAP = {
    'xai_colossus': 1,
    'aws_rainier': 2,
    'microsoft_openai': 3,
    'meta': 4,
    'google_tpu': 5,
}

# PPAs extracted from insights
PPAS = [
    {'buyer': 'Microsoft', 'provider': 'Constellation', 'type': 'nuclear_restart', 'capacity_mw': 835, 'target_year': 2028, 'source': 'power_grid.json'},
    {'buyer': 'Amazon', 'provider': 'X-energy', 'type': 'smr', 'capacity_mw': 320, 'target_year': 2030, 'source': 'power_grid.json'},
    {'buyer': 'Alphabet', 'provider': 'Kairos', 'type': 'molten_salt', 'capacity_mw': 500, 'target_year': 2035, 'source': 'power_grid.json'},
]

# Observations extracted from insights
OBSERVATIONS = [
    {'category': 'historical', 'topic': 'gpu_scaling', 'year_start': 2020, 'year_end': 2020, 'content': 'Largest clusters 10-16k GPUs (V100/A100 era)', 'source': 'historical_trends.json'},
    {'category': 'historical', 'topic': 'gpu_scaling', 'year_start': 2022, 'year_end': 2023, 'content': '100-150k H100 clusters became standard', 'source': 'historical_trends.json'},
    {'category': 'historical', 'topic': 'gpu_scaling', 'year_start': 2024, 'year_end': 2025, 'content': '200-600k accelerator mega-clusters operational', 'source': 'historical_trends.json'},
    {'category': 'forecast', 'topic': 'gpu_scaling', 'year_start': 2026, 'year_end': 2026, 'content': '500k-1M+ accelerator facilities announced', 'source': 'historical_trends.json'},
    {'category': 'trend', 'topic': 'capex', 'year_start': 2022, 'year_end': None, 'content': 'ChatGPT launch (Nov 2022) triggered 55% YoY growth by 2024', 'source': 'historical_trends.json'},
    {'category': 'trend', 'topic': 'construction', 'year_start': 2024, 'year_end': 2024, 'content': 'xAI built 100k cluster in 122 days', 'source': 'historical_trends.json'},
]

# Bottleneck supplier backfill
BOTTLENECK_SUPPLIERS = {
    'CoWoS advanced packaging': 'TSMC',
    'N3/N2 process capacity': 'TSMC',
}


def group_a_time_series_merge(conn):
    """Group A: Merge historical_gpu_counts into cluster_snapshots"""
    print("\n=== GROUP A: Time-series merge ===")
    cursor = conn.cursor()

    # Step 1: Rename snapshot_type to data_type
    print("  Renaming snapshot_type -> data_type...")
    cursor.execute("ALTER TABLE cluster_snapshots RENAME COLUMN snapshot_type TO data_type")

    # Step 2: Migrate historical data
    print("  Migrating historical_gpu_counts...")

    # Get historical records
    cursor.execute("SELECT cluster_name, date, gpu_count, gpu_type, verified, source, notes FROM historical_gpu_counts")
    historical = cursor.fetchall()

    migrated = 0
    skipped = 0
    for row in historical:
        cluster_name, date, gpu_count, gpu_type, verified, source, notes = row

        # Map name to cluster_id
        cluster_id = NAME_MAP.get(cluster_name)
        if not cluster_id:
            print(f"    WARNING: No mapping for '{cluster_name}', skipping")
            skipped += 1
            continue

        # Normalize date to YYYY-MM-DD
        if len(date) == 7:  # YYYY-MM
            date = date + '-01'

        # Handle Google NULL counts - mark as estimate
        if cluster_name == 'google_tpu' and gpu_count is None:
            notes = (notes or '') + ' [GPU count not disclosed]'

        # Check for duplicates (same cluster_id + date + data_type)
        cursor.execute("""
            SELECT id FROM cluster_snapshots
            WHERE cluster_id = ? AND date = ? AND data_type = 'actual'
        """, (cluster_id, date))

        if cursor.fetchone():
            print(f"    Skipping duplicate: cluster {cluster_id}, date {date}")
            skipped += 1
            continue

        # Insert as 'actual' data type
        cursor.execute("""
            INSERT INTO cluster_snapshots
            (cluster_id, date, data_type, accelerator_count, accelerator_type, verified, source, notes)
            VALUES (?, ?, 'actual', ?, ?, ?, ?, ?)
        """, (cluster_id, date, gpu_count, gpu_type, verified, source, notes))
        migrated += 1

    print(f"  Migrated {migrated} records, skipped {skipped}")

    # Step 3: Normalize existing dates to YYYY-MM-DD
    print("  Normalizing date formats...")
    cursor.execute("""
        UPDATE cluster_snapshots
        SET date = date || '-01'
        WHERE length(date) = 7
    """)
    print(f"  Updated {cursor.rowcount} date formats")

    conn.commit()
    print("  Group A complete.")


def group_b_junk_drawer_cleanup(conn):
    """Group B: Clean up insights junk drawer"""
    print("\n=== GROUP B: Junk drawer cleanup ===")
    cursor = conn.cursor()

    # Step 1: Create power_purchase_agreements table
    print("  Creating power_purchase_agreements table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS power_purchase_agreements (
            id INTEGER PRIMARY KEY,
            buyer_id INTEGER REFERENCES companies(id),
            provider TEXT NOT NULL,
            type TEXT CHECK(type IN ('nuclear_restart', 'smr', 'molten_salt', 'solar', 'wind')),
            capacity_mw INTEGER NOT NULL,
            target_year INTEGER,
            status TEXT,
            verified INTEGER DEFAULT 0,
            source TEXT
        )
    """)

    # Insert PPAs
    for ppa in PPAS:
        cursor.execute("SELECT id FROM companies WHERE name = ?", (ppa['buyer'],))
        buyer_row = cursor.fetchone()
        if buyer_row:
            cursor.execute("""
                INSERT INTO power_purchase_agreements
                (buyer_id, provider, type, capacity_mw, target_year, status, source)
                VALUES (?, ?, ?, ?, ?, 'announced', ?)
            """, (buyer_row[0], ppa['provider'], ppa['type'], ppa['capacity_mw'], ppa['target_year'], ppa['source']))
    print(f"  Inserted {len(PPAS)} PPAs")

    # Step 2: Create observations table
    print("  Creating observations table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS observations (
            id INTEGER PRIMARY KEY,
            category TEXT NOT NULL CHECK(category IN ('historical', 'forecast', 'constraint', 'trend')),
            topic TEXT,
            year_start INTEGER,
            year_end INTEGER,
            content TEXT NOT NULL,
            source TEXT
        )
    """)

    # Insert observations
    for obs in OBSERVATIONS:
        cursor.execute("""
            INSERT INTO observations
            (category, topic, year_start, year_end, content, source)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (obs['category'], obs['topic'], obs['year_start'], obs['year_end'], obs['content'], obs['source']))
    print(f"  Inserted {len(OBSERVATIONS)} observations")

    # Step 3: Create customer_products table
    print("  Creating customer_products table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS customer_products (
            id INTEGER PRIMARY KEY,
            allocation_id INTEGER REFERENCES customer_allocation(id),
            product_name TEXT NOT NULL
        )
    """)

    # Extract products from customer_allocation
    cursor.execute("SELECT id, products FROM customer_allocation WHERE products IS NOT NULL")
    allocations = cursor.fetchall()

    products_count = 0
    for alloc_id, products_json in allocations:
        if products_json:
            try:
                # Handle both JSON array and Python list repr
                if products_json.startswith('['):
                    products = json.loads(products_json.replace("'", '"'))
                else:
                    products = [products_json]

                for product in products:
                    cursor.execute("""
                        INSERT INTO customer_products (allocation_id, product_name)
                        VALUES (?, ?)
                    """, (alloc_id, product.strip()))
                    products_count += 1
            except (json.JSONDecodeError, ValueError) as e:
                print(f"    WARNING: Could not parse products for allocation {alloc_id}: {e}")
    print(f"  Extracted {products_count} products")

    # Step 4: Create bottleneck_history table
    print("  Creating bottleneck_history table...")
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bottleneck_history (
            id INTEGER PRIMARY KEY,
            bottleneck_id INTEGER REFERENCES bottlenecks(id),
            date TEXT NOT NULL,
            status TEXT NOT NULL,
            capacity_percent INTEGER,
            notes TEXT,
            source TEXT
        )
    """)

    # Seed with current status from bottlenecks table
    cursor.execute("SELECT id, status FROM bottlenecks WHERE status IS NOT NULL")
    bottlenecks = cursor.fetchall()
    for bn_id, status in bottlenecks:
        cursor.execute("""
            INSERT INTO bottleneck_history (bottleneck_id, date, status, notes)
            VALUES (?, '2026-01-01', ?, 'Initial status from migration')
        """, (bn_id, status))
    print(f"  Seeded {len(bottlenecks)} bottleneck history records")

    conn.commit()
    print("  Group B complete.")


def group_c_quick_fixes(conn):
    """Group C: Quick fixes for minor issues"""
    print("\n=== GROUP C: Quick fixes ===")
    cursor = conn.cursor()

    # Step 1: Fix global_metrics names (remove year from metric_name)
    print("  Fixing global_metrics names...")
    cursor.execute("""
        UPDATE global_metrics
        SET metric_name = 'total_inference_power_gw'
        WHERE metric_name LIKE 'total_inference_power_gw_%'
    """)
    print(f"  Updated {cursor.rowcount} global_metrics names")

    # Step 2: Backfill bottleneck suppliers
    print("  Backfilling bottleneck suppliers...")
    for bn_type, supplier in BOTTLENECK_SUPPLIERS.items():
        cursor.execute("""
            UPDATE bottlenecks
            SET dominant_supplier = ?
            WHERE type = ? AND dominant_supplier IS NULL
        """, (supplier, bn_type))
    print(f"  Backfilled {len(BOTTLENECK_SUPPLIERS)} suppliers")

    # Step 3: Fix construction_speed (convert months to days, recreate table)
    print("  Fixing construction_speed table...")

    # Get current data
    cursor.execute("SELECT name, days, months, year, notes FROM construction_speed")
    speed_data = cursor.fetchall()

    # Drop and recreate without months column
    cursor.execute("DROP TABLE construction_speed")
    cursor.execute("""
        CREATE TABLE construction_speed (
            id INTEGER PRIMARY KEY,
            name TEXT NOT NULL UNIQUE,
            days INTEGER NOT NULL,
            year INTEGER,
            notes TEXT
        )
    """)

    # Reinsert with converted values
    for name, days, months, year, notes in speed_data:
        final_days = days if days else (months * 30 if months else None)
        if final_days:
            cursor.execute("""
                INSERT INTO construction_speed (name, days, year, notes)
                VALUES (?, ?, ?, ?)
            """, (name, final_days, year, notes))
    print(f"  Rebuilt construction_speed with {len(speed_data)} records")

    # Step 4: Remove products column from customer_allocation (recreate table)
    print("  Removing products column from customer_allocation...")

    cursor.execute("SELECT customer_id, year, allocation_percent, total_demand_wafers, tsmc_wafers, osat_wafers, source FROM customer_allocation")
    alloc_data = cursor.fetchall()

    cursor.execute("DROP TABLE customer_allocation")
    cursor.execute("""
        CREATE TABLE customer_allocation (
            id INTEGER PRIMARY KEY,
            customer_id INTEGER REFERENCES companies(id),
            year INTEGER,
            allocation_percent REAL,
            total_demand_wafers INTEGER,
            tsmc_wafers INTEGER,
            osat_wafers INTEGER,
            source TEXT
        )
    """)

    for row in alloc_data:
        cursor.execute("""
            INSERT INTO customer_allocation
            (customer_id, year, allocation_percent, total_demand_wafers, tsmc_wafers, osat_wafers, source)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, row)
    print(f"  Rebuilt customer_allocation with {len(alloc_data)} records")

    conn.commit()
    print("  Group C complete.")


def phase_d_update_views(conn):
    """Phase D: Update views to use unified data"""
    print("\n=== PHASE D: Update views ===")
    cursor = conn.cursor()

    # Drop old views
    old_views = ['v_training_forecast', 'v_cluster_timeline']
    for view in old_views:
        cursor.execute(f"DROP VIEW IF EXISTS {view}")
    print(f"  Dropped {len(old_views)} old views")

    # Create v_cluster_timeline (all clusters, all time)
    print("  Creating v_cluster_timeline...")
    cursor.execute("""
        CREATE VIEW v_cluster_timeline AS
        SELECT
            c.name as cluster_name,
            co.name as operator,
            c.cluster_type,
            cs.date,
            cs.data_type,
            cs.accelerator_count,
            cs.accelerator_type,
            cs.power_mw,
            cs.verified
        FROM cluster_snapshots cs
        JOIN clusters c ON cs.cluster_id = c.id
        JOIN companies co ON c.operator_id = co.id
        ORDER BY c.name, cs.date
    """)

    # Create v_training_full (training clusters, 2020-2028)
    print("  Creating v_training_full...")
    cursor.execute("""
        CREATE VIEW v_training_full AS
        SELECT
            c.name,
            cs.date,
            cs.data_type,
            cs.accelerator_count,
            cs.power_mw
        FROM cluster_snapshots cs
        JOIN clusters c ON cs.cluster_id = c.id
        WHERE c.cluster_type = 'training'
        ORDER BY c.name, cs.date
    """)

    # Create v_ppa_summary
    print("  Creating v_ppa_summary...")
    cursor.execute("""
        CREATE VIEW v_ppa_summary AS
        SELECT
            co.name as buyer,
            p.provider,
            p.type,
            p.capacity_mw,
            p.target_year,
            p.status
        FROM power_purchase_agreements p
        JOIN companies co ON p.buyer_id = co.id
        ORDER BY p.target_year
    """)

    conn.commit()
    print("  Phase D complete.")


def phase_e_cleanup(conn):
    """Phase E: Drop old tables"""
    print("\n=== PHASE E: Cleanup ===")
    cursor = conn.cursor()

    # Drop historical_gpu_counts (merged into cluster_snapshots)
    cursor.execute("DROP TABLE IF EXISTS historical_gpu_counts")
    print("  Dropped historical_gpu_counts")

    # Drop insights (split into PPAs and observations)
    cursor.execute("DROP TABLE IF EXISTS insights")
    print("  Dropped insights")

    conn.commit()
    print("  Phase E complete.")


def main():
    print(f"Opening database: {DB_PATH}")
    conn = sqlite3.connect(DB_PATH)

    try:
        # Execute in order (Groups A, B, C can conceptually run in parallel,
        # but SQLite requires sequential execution)
        group_a_time_series_merge(conn)
        group_b_junk_drawer_cleanup(conn)
        group_c_quick_fixes(conn)
        phase_d_update_views(conn)
        phase_e_cleanup(conn)

        print("\n" + "=" * 50)
        print("Migration complete!")
        print("=" * 50)

        # Quick verification
        cursor = conn.cursor()
        cursor.execute("SELECT COUNT(*) FROM cluster_snapshots WHERE data_type = 'actual'")
        actual_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM cluster_snapshots WHERE data_type = 'forecast'")
        forecast_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM power_purchase_agreements")
        ppa_count = cursor.fetchone()[0]
        cursor.execute("SELECT COUNT(*) FROM observations")
        obs_count = cursor.fetchone()[0]

        print(f"\nQuick stats:")
        print(f"  cluster_snapshots: {actual_count} actual, {forecast_count} forecast")
        print(f"  power_purchase_agreements: {ppa_count}")
        print(f"  observations: {obs_count}")

    except Exception as e:
        print(f"\nERROR: {e}")
        print("Rolling back...")
        conn.rollback()
        raise
    finally:
        conn.close()


if __name__ == "__main__":
    main()
