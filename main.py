import polars as pl

import typer

app = typer.Typer()

@app.command()
def get_allocation(file: str, multipler: float):
    data = pl.read_excel(file)
    assets = data.columns[3:]

    total_weight = (data[assets].sum_horizontal() * data["Weight"]).sum()
    strategy_sum = data.select(((pl.col(assets)*pl.col("Weight")).sum()/total_weight*multipler).round().cast(pl.Int64)).unpivot()
    
    with pl.Config(tbl_rows = -1):
        print(strategy_sum)


if __name__ == "__main__":
    app()
