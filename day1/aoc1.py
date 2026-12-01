import polars as pl


if __name__ == "__main__":
    counts = ( pl
        .read_csv(
            "day1/aoc1.csv", 
            has_header=False
        )
        .group_by("column_0")
        .agg(
            pl.len()
        )
        .sort(
            "len", 
            descending=True
        )
        .get_column("column_0")
    )
    sol1 = ( counts
        .head(3)
        .product()
    )
    sol2 = ( counts
        .tail(3)
        .product()
    )

    print("part1:", sol1)
    print("part2:", sol2)


