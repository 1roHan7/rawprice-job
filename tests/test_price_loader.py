from rawprice_job.price_loader import PriceLoader

def test_count_row_returns_number_of_rows(tmp_path):
    # arrange: make a file path "prices.csv" inside tmp_path
    # write 4 lines into it: the header "ticker,price,date" and 3 data rows
    # act:  count = PriceLoader(<path as a string>).count_row()
    # assert: count is 3
    
    f = tmp_path / "prices.csv"    # "/" builds a path inside it; the file doesn't exist yet
    f.write_text("hello")          # this creates the file and writes the text   
