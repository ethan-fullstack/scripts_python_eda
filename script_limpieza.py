def clean_column(df, column_name):
    """
    Applies common cleaning steps to a specified column in a DataFrame.

    Args:
        df (pd.DataFrame): The DataFrame to clean.
        column_name (str): The name of the column to clean.

    Returns:
        pd.DataFrame: The DataFrame with the cleaned column.
    """
    # Replace True/False with None (as seen in 'Total years of experience')
    df[column_name].replace(True, None, inplace=True)
    df[column_name].replace(False, None, inplace=True)

    # Remove spaces, '+' and '-' (as seen in 'Yearly bonus + stocks in EUR')
    if df[column_name].dtype == 'object':
      df[column_name] = df[column_name].str.replace(' ', '', regex=False)
      df[column_name] = df[column_name].str.replace('+', '', regex=False)
      df[column_name] = df[column_name].str.replace('-', '', regex=False)
      df[column_name] = df[column_name].str.replace(',', '.', regex=False) # Replace comma with dot for numerical conversion


    # Attempt to convert to float and then int if applicable, handling errors
    try:
        df[column_name] = pd.to_numeric(df[column_name], errors='coerce')
        # If all values are non-null after coercion, convert to int
        if df[column_name].notna().all():
            df[column_name] = df[column_name].astype(int)
    except ValueError:
        # If conversion to numeric fails, keep as is or handle appropriately
        print(f"Could not convert column {column_name} to numeric. Keeping original dtype.")
    return df

# Example usage:
# data = clean_column(data, 'Total years of experience')
# data = clean_column(data, 'Yearly bonus + stocks in EUR')