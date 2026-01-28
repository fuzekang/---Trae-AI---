import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
import shap
import matplotlib.pyplot as plt

# ---------------------- 1. 模拟A股特征数据 ----------------------
np.random.seed(42)  # 固定随机种子，结果可复现
n_samples = 1000  # 样本数量

# 定义A股核心特征
data = {
    "PE": np.random.normal(20, 8, n_samples),  # 市盈率
    "PB": np.random.normal(2.5, 1.2, n_samples),  # 市净率
    "Volume": np.random.normal(100000000, 50000000, n_samples),  # 成交量
    "Turnover": np.random.normal(2.5, 1.0, n_samples),  # 换手率
    "Daily_Return": np.random.normal(0.002, 0.02, n_samples),  # 日涨跌幅
    "MA_5_vs_20": np.random.randint(0, 2, n_samples)  # 5日均线是否多头排列（0否1是）
}
df = pd.DataFrame(data)

# 构造目标变量：次日股价是否上涨（1涨，0跌）
df["Target"] = np.where(
    (df["Daily_Return"] > 0.005) & (df["MA_5_vs_20"] == 1), 1, 0
)

# 划分特征和标签
X = df.drop("Target", axis=1)
y = df["Target"]

# ---------------------- 2. 训练随机森林模型 ----------------------
model = RandomForestClassifier(
    n_estimators=100,
    max_depth=10,
    random_state=42,
    n_jobs=-1
)
model.fit(X, y)

# ---------------------- 3. 计算SHAP值 ----------------------
# 初始化SHAP解释器（TreeExplainer适用于树模型）
explainer = shap.TreeExplainer(model)
shap_values = explainer.shap_values(X)

# 处理不同版本的SHAP输出格式
if isinstance(shap_values, list):
    shap_values_class1 = shap_values[1]  # 二分类模型取正类的SHAP值
else:
    # 随机森林的shap_values可能是三维数组 (n_samples, n_features, n_classes)
    if len(shap_values.shape) == 3:
        shap_values_class1 = shap_values[:, :, 1]  # 取正类的SHAP值
    else:
        shap_values_class1 = shap_values

# ---------------------- 4. 绘制SHAP摘要图 ----------------------
plt.figure(figsize=(10, 6))
shap.summary_plot(
    shap_values_class1,
    X,
    feature_names=X.columns,
    plot_type="dot",  # dot图展示特征影响分布
    show=False
)
plt.title("SHAP Summary Plot for A-Shares Price Prediction Model", fontsize=14)
plt.tight_layout()
plt.show()

# ---------------------- 5. 绘制SHAP依赖图 ----------------------
# 选择核心特征（如Daily_Return日涨跌幅）绘制依赖图
plt.figure(figsize=(10, 6))
shap.dependence_plot(
    "Daily_Return",  # 目标特征
    shap_values_class1,
    X,
    feature_names=X.columns,
    interaction_index="MA_5_vs_20",  # 交互特征（均线排列）
    show=False
)
plt.title("SHAP Dependence Plot: Daily_Return vs SHAP Value", fontsize=14)
plt.tight_layout()
plt.show()
