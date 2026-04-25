# 参数区
start_date = '20190102'
renew_start_date = '20250827'
end_date = '20251031'
data_path = f"merged_data/a-stock-{start_date}-{end_date}.fea"


# 0_get_data
token = ''
data_folder_path = r'D:\Quant\data\daily_data'


# 0_make_matrix_data
data_fields = ['open', 'close', 'high', 'low', 'volume', 'amount']
matrix_path = r"D:\Quant\data\matrix_data"
matrix_data_paths = {datafield: f"{matrix_path}/a-stock-{datafield}-{start_date}-{end_date}.fea" for datafield in data_fields}


# 1_make_factor
dataset_name = "qlib158"
factor_folder_path = f"D:/Quant/data/factor_data"
dataset_path = f"D:/Quant/data/factor_data/{dataset_name}"

# 1_make_label
label_folder_path = f"D:/Quant/data/label"
label_path = f"D:/Quant/data/label/label.pkl"
label_fea_path = f"{label_folder_path}/label.fea"


# 2_factor_ana
backtest_path = f"D:/Quant/data/backtest/{dataset_name}"
factor_path = f"{dataset_path}/kmid.fea"                                    # for single factor test
ic_path = f"{backtest_path}/{dataset_name}_ic.fea"
result_summaries_path = f"{backtest_path}/{dataset_name}_result_summaries.fea"
PnL_path = f'{backtest_path}/PnL'
good_factor_path = f"{backtest_path}/{dataset_name}_good_factors.pkl"


# 3_fitting_eval
split_params = {
    "test_start_date": "2025-01-01",
    "split_method": "split_by_date",
    "split_kwargs":{
        "train_end_date": "2023-12-31",
        "valid_end_date": "2024-12-31"
    }
}


model_name = ['ols','xgb']
cpt_path = {mdl_name:f"cpts/{mdl_name}_alpha149.pkl" for mdl_name in model_name}


training = True

# 3_clear_factor
model_path = f"D:/Quant/data/model"






