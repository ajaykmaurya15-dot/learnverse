P = []
def page(title, version, concept, flow, code, output, out_type="terminal", run=True,
         level=None, refs=None):
    P.append(dict(title=title, version=version, concept=concept, flow=flow,
                  code=code.strip("\n"), output=output.strip("\n"), outputType=out_type,
                  language="python", _run=run,
                  level=level, refs=refs or []))

page("What Is Machine Learning?", "NumPy 2",
 "Normal code: you write the rule. Machine learning: you give examples and the computer finds the rule itself, then uses it on new inputs.",
 ["examples (data)", "learn the rule", "new input", "prediction"],
 """
import numpy as np

# Data: hours studied -> marks. We never tell the computer the rule.
hours = np.array([1, 2, 3, 4, 5])
marks = np.array([52, 61, 70, 79, 88])

slope, intercept = np.polyfit(hours, marks, deg=1)   # "learn" a straight line
print(f"learned rule: marks = {slope:.1f} * hours + {intercept:.1f}")
print("prediction for 6 hours:", round(slope * 6 + intercept))
""", """
learned rule: marks = 9.0 * hours + 43.0
prediction for 6 hours: 97
""",
 level='basic', refs=[
  {"title": 'scikit-learn: Getting Started', "url": 'https://scikit-learn.org/stable/getting_started.html'},
  {"title": 'numpy.polyfit', "url": 'https://numpy.org/doc/stable/reference/generated/numpy.polyfit.html'}])

page("Data as Arrays: X and y", "NumPy 2",
 "ML data is a table: X holds one row per sample and one column per feature; y holds the answer (label) for each row.",
 ["table of samples", "X (rows × features)", "y (labels)", "ready to train"],
 """
import numpy as np

# X: one row per sample, one column per feature
X = np.array([[150, 50],      # height cm, weight kg
              [160, 58],
              [170, 68],
              [180, 80]])
y = np.array([0, 0, 1, 1])    # label for each row

print("X shape:", X.shape, " y shape:", y.shape)
print("first sample:", X[0], "label:", y[0])
print("height column:", X[:, 0])
print("mean of each feature:", X.mean(axis=0))
print("rows with height > 155:")
print(X[X[:, 0] > 155])
""", """
X shape: (4, 2)  y shape: (4,)
first sample: [150  50] label: 0
height column: [150 160 170 180]
mean of each feature: [165.  64.]
rows with height > 155:
[[160  58]
 [170  68]
 [180  80]]
""",
 level='basic', refs=[
  {"title": 'NumPy: Absolute Basics for Beginners', "url": 'https://numpy.org/doc/stable/user/absolute_beginners.html'},
  {"title": 'NumPy Quickstart: Indexing & Slicing', "url": 'https://numpy.org/doc/stable/user/quickstart.html#indexing-slicing-and-iterating'}])

page("Your First Model: fit → predict", "scikit-learn 1.9",
 "Every scikit-learn model works the same way: create it, call fit(X, y) to learn, then predict(new_X) to answer.",
 ["iris data", "model.fit(X, y)", "model.predict(new)", "species"],
 """
from sklearn.datasets import load_iris
from sklearn.neighbors import KNeighborsClassifier

iris = load_iris()
X, y = iris.data, iris.target          # 150 flowers, 4 measurements each
names = iris.target_names.tolist()
print(X.shape, names)

model = KNeighborsClassifier(n_neighbors=3)
model.fit(X, y)                        # 1. learn from examples

new_flowers = [[5.0, 3.5, 1.4, 0.2],   # sepal len, sepal wid, petal len, petal wid
               [6.7, 3.0, 5.2, 2.3]]
pred = model.predict(new_flowers)      # 2. predict unseen data
print([names[p] for p in pred])
""", """
(150, 4) ['setosa', 'versicolor', 'virginica']
['setosa', 'virginica']
""",
 level='basic', refs=[
  {"title": 'Getting Started: fit and predict', "url": 'https://scikit-learn.org/stable/getting_started.html#fitting-and-predicting-estimator-basics'},
  {"title": 'User Guide: Nearest Neighbors', "url": 'https://scikit-learn.org/stable/modules/neighbors.html'}])

page("Train/Test Split & Accuracy", "scikit-learn 1.9",
 "Never grade a model on the data it learned from. Hide part of the data as a test set and score the model on it.",
 ["all data", "split 75 / 25", "train on 75%", "score on hidden 25%"],
 """
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import accuracy_score

X, y = load_iris(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y)
print("train:", len(X_train), " test:", len(X_test))

model = KNeighborsClassifier(n_neighbors=3).fit(X_train, y_train)
y_pred = model.predict(X_test)                 # data the model never saw
print("first 10 predicted:", y_pred[:10])
print("first 10 actual:   ", y_test[:10])
print(f"test accuracy: {accuracy_score(y_test, y_pred):.3f}")
""", """
train: 112  test: 38
first 10 predicted: [0 1 1 1 0 1 2 2 2 2]
first 10 actual:    [0 1 1 1 0 1 2 2 2 2]
test accuracy: 0.974
""",
 level='basic', refs=[
  {"title": 'User Guide: Cross-validation', "url": 'https://scikit-learn.org/stable/modules/cross_validation.html'},
  {"title": 'train_test_split API', "url": 'https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.train_test_split.html'}])

page("Linear Regression", "scikit-learn 1.9",
 "Regression predicts a number. Linear regression learns one weight per feature plus a bias, and adds them up.",
 ["features", "× weights + bias", "predicted number", "error"],
 """
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error

# flat size (sq ft) and age (years) -> rent (thousands of rupees / month)
X = np.array([[500, 10], [650, 5], [800, 8], [900, 2], [1100, 15], [1200, 3]])
y = np.array([12.0, 16.5, 18.0, 23.0, 21.0, 29.5])

model = LinearRegression().fit(X, y)
print("weights per feature:", model.coef_.round(3))
print("bias (intercept):  ", round(model.intercept_, 2))

pred = model.predict([[1000, 4]])
print(f"rent for 1000 sq ft, 4 yrs old: {pred[0]:.1f}k")
print(f"mean abs error on training data: {mean_absolute_error(y, model.predict(X)):.2f}k")
""", """
weights per feature: [ 0.02  -0.477]
bias (intercept):   5.98
rent for 1000 sq ft, 4 yrs old: 24.4k
mean abs error on training data: 0.40k
""",
 level='basic', refs=[
  {"title": 'User Guide: Ordinary Least Squares', "url": 'https://scikit-learn.org/stable/modules/linear_model.html#ordinary-least-squares'}])

page("Feature Scaling & Pipelines", "scikit-learn 1.9",
 "Features with big numbers drown out small ones. StandardScaler puts them on the same scale, and a Pipeline makes sure it learns only from training data.",
 ["raw features", "StandardScaler", "model", "score"],
 """
from sklearn.datasets import load_wine
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

X, y = load_wine(return_X_y=True)
print("magnesium range:", X[:, 4].min(), "to", X[:, 4].max())
print("proline range:  ", X[:, 12].min(), "to", X[:, 12].max())   # dominates distances!
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=0, stratify=y)

raw = KNeighborsClassifier().fit(X_train, y_train)
print(f"without scaling: {raw.score(X_test, y_test):.3f}")

pipe = make_pipeline(StandardScaler(), KNeighborsClassifier())
pipe.fit(X_train, y_train)            # scaler learns mean/std from TRAIN only
print(f"with scaling:    {pipe.score(X_test, y_test):.3f}")
print(pipe)
""", """
magnesium range: 70.0 to 162.0
proline range:   278.0 to 1680.0
without scaling: 0.667
with scaling:    0.933
Pipeline(steps=[('standardscaler', StandardScaler()),
                ('kneighborsclassifier', KNeighborsClassifier())])
""",
 level='advanced', refs=[
  {"title": 'Getting Started: Pipelines', "url": 'https://scikit-learn.org/stable/getting_started.html#pipelines-chaining-pre-processors-and-estimators'},
  {"title": 'User Guide: Standardization', "url": 'https://scikit-learn.org/stable/modules/preprocessing.html#standardization-or-mean-removal-and-variance-scaling'},
  {"title": 'User Guide: Pipeline', "url": 'https://scikit-learn.org/stable/modules/compose.html#pipeline-chaining-estimators'}])

page("Overfitting", "scikit-learn 1.9",
 "A model that memorises the training data scores perfectly there but no better on new data. Watch the gap between train and test score.",
 ["simple model", "deeper model", "train ↑ 1.000", "test stops improving"],
 """
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier

X, y = load_breast_cancer(return_X_y=True)
X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=1, stratify=y)

print("depth  train   test")
for depth in [1, 2, 3, 5, 10, None]:
    tree = DecisionTreeClassifier(max_depth=depth, random_state=0).fit(X_train, y_train)
    print(f"{str(depth):>5}  {tree.score(X_train, y_train):.3f}  {tree.score(X_test, y_test):.3f}")
""", """
depth  train   test
    1  0.923  0.902
    2  0.965  0.937
    3  0.972  0.944
    5  0.993  0.937
   10  1.000  0.937
 None  1.000  0.937
""",
 level='basic', refs=[
  {"title": 'User Guide: Decision Trees', "url": 'https://scikit-learn.org/stable/modules/tree.html'},
  {"title": 'User Guide: Cross-validation', "url": 'https://scikit-learn.org/stable/modules/cross_validation.html'}])

page("Cross-Validation", "scikit-learn 1.9",
 "One split can be lucky. Cross-validation trains and tests 5 times on different folds and reports the average and spread.",
 ["data → 5 folds", "train on 4, test on 1", "repeat 5×", "mean ± std"],
 """
from sklearn.datasets import load_digits
from sklearn.model_selection import cross_val_score
from sklearn.linear_model import LogisticRegression
from sklearn.neighbors import KNeighborsClassifier
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import make_pipeline

X, y = load_digits(return_X_y=True)        # 1797 tiny 8x8 images of digits 0-9
models = {
    "logistic": make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000)),
    "knn":      KNeighborsClassifier(n_neighbors=3),
}
for name, model in models.items():
    scores = cross_val_score(model, X, y, cv=5)    # 5 train/test rounds
    print(f"{name:>8}: {scores.round(3)}  mean={scores.mean():.3f} +/- {scores.std():.3f}")
""", """
logistic: [0.914 0.881 0.944 0.964 0.9  ]  mean=0.920 +/- 0.030
     knn: [0.956 0.958 0.967 0.986 0.967]  mean=0.967 +/- 0.011
""",
 level='advanced', refs=[
  {"title": 'Getting Started: Model evaluation', "url": 'https://scikit-learn.org/stable/getting_started.html#model-evaluation'},
  {"title": 'User Guide: Cross-validation', "url": 'https://scikit-learn.org/stable/modules/cross_validation.html'}])

page("Linear Regression from Scratch", "NumPy 2 + scikit-learn 1.9",
 "A linear model is just weights + a bias. NumPy's least-squares solver finds the same numbers that scikit-learn does, in one line.",
 ["X + column of 1s", "np.linalg.lstsq", "weights & bias", "same as LinearRegression"],
 """
import numpy as np
from sklearn.linear_model import LinearRegression

rng = np.random.default_rng(0)
X = rng.uniform(0, 10, size=(50, 2))                         # 50 samples, 2 features
y = 3 * X[:, 0] - 2 * X[:, 1] + 5 + rng.normal(0, 0.5, 50)   # true rule + noise

# From scratch: add a column of 1s for the bias, then solve least squares
X1 = np.column_stack([X, np.ones(len(X))])
w, *_ = np.linalg.lstsq(X1, y)
print("numpy  weights:", w[:2].round(3), "bias:", w[2].round(3))

model = LinearRegression().fit(X, y)
print("sklearn weights:", model.coef_.round(3), "bias:", model.intercept_.round(3))
print("same answer?", np.allclose(w[:2], model.coef_) and np.isclose(w[2], model.intercept_))
""", """
numpy  weights: [ 3.024 -1.953] bias: 4.589
sklearn weights: [ 3.024 -1.953] bias: 4.589
same answer? True
""",
 level='advanced', refs=[
  {"title": 'numpy.linalg.lstsq', "url": 'https://numpy.org/doc/stable/reference/generated/numpy.linalg.lstsq.html'},
  {"title": 'User Guide: Ordinary Least Squares', "url": 'https://scikit-learn.org/stable/modules/linear_model.html#ordinary-least-squares'}])

page("Logistic Regression the 1.9 Way", "scikit-learn 1.8 / 1.9 (2025-26)",
 "penalty= is deprecated: control regularisation with C (smaller = stronger) and l1_ratio (0 = L2, 1 = L1). L1 switches useless features off completely.",
 ["30 features", "C + l1_ratio", "L1 zeroes weights", "simpler model"],
 """
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)          # 30 features
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0, stratify=y)

for l1_ratio in [0.0, 1.0]:                          # 0 = L2 (ridge), 1 = L1 (lasso)
    model = make_pipeline(StandardScaler(),
        LogisticRegression(C=0.1, l1_ratio=l1_ratio, solver="saga", max_iter=5000))
    model.fit(X_tr, y_tr)
    coefs = model[-1].coef_.ravel()
    print(f"l1_ratio={l1_ratio}: test acc {model.score(X_te, y_te):.3f}, "
          f"features used {np.count_nonzero(coefs)}/30")
""", """
l1_ratio=0.0: test acc 0.958, features used 30/30
l1_ratio=1.0: test acc 0.937, features used 6/30
""",
 level='advanced', refs=[
  {"title": 'User Guide: Logistic regression', "url": 'https://scikit-learn.org/stable/modules/linear_model.html#logistic-regression'},
  {"title": 'scikit-learn 1.8 release notes', "url": 'https://scikit-learn.org/stable/whats_new/v1.8.html'}])

page("Watching Training with Callbacks", "scikit-learn 1.9 (2026, experimental)",
 "New, experimental callbacks let you watch fit() step by step: ScoringMonitor scores the model after every solver iteration.",
 ["set_callbacks(monitor)", "fit()", "score each step", "get_logs()"],
 """
from sklearn.callback import ScoringMonitor
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True)
X = StandardScaler().fit_transform(X)

monitor = ScoringMonitor(scoring="accuracy")       # score after every step
model = LogisticRegression().set_callbacks(monitor)
model.fit(X, y)

steps = [r for r in monitor.get_logs().data if r["task_name"] == "lbfgs-iter"]
for r in steps[:6]:                                # one row per solver iteration
    print(f"step {r['task_id']}: accuracy {r['accuracy']:.3f}")
print(f"... {len(steps)} steps in total, final accuracy {steps[-1]['accuracy']:.3f}")
""", """
step 0: accuracy 0.933
step 1: accuracy 0.958
step 2: accuracy 0.982
step 3: accuracy 0.984
step 4: accuracy 0.982
step 5: accuracy 0.984
... 19 steps in total, final accuracy 0.988
""",
 level='expert', refs=[
  {"title": 'User Guide: Callbacks', "url": 'https://scikit-learn.org/stable/callbacks.html'},
  {"title": 'scikit-learn 1.9 release notes', "url": 'https://scikit-learn.org/stable/whats_new/v1.9.html'}])

page("Picking a Threshold", "scikit-learn 1.9 (2026)",
 "A classifier gives probabilities; 0.5 is only the default cut-off. metric_at_thresholds scores every threshold so you can pick the one that fits your goal.",
 ["probabilities", "try every threshold", "score each", "best cut-off"],
 """
import numpy as np
from sklearn.datasets import load_breast_cancer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import metric_at_thresholds, fbeta_score, recall_score
from sklearn.model_selection import train_test_split

X, y = load_breast_cancer(return_X_y=True)
X, y = X[:, [0, 1]], 1 - y           # 2 features (radius, texture); 1 = malignant
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0, stratify=y)
model = LogisticRegression(max_iter=1000).fit(X_tr, y_tr)
proba = model.predict_proba(X_te)[:, 1]          # P(malignant)

# Missing a cancer is worse than a false alarm -> F2 weighs recall 2x
scores, thresholds = metric_at_thresholds(
    y_te, proba, fbeta_score, metric_params={"beta": 2})
best = thresholds[np.argmax(scores)]

for t in [0.5, best]:
    pred = proba >= t
    print(f"threshold {t:.3f}: F2 {fbeta_score(y_te, pred, beta=2):.3f}, "
          f"cancers caught {recall_score(y_te, pred):.1%}")
""", """
threshold 0.500: F2 0.865, cancers caught 84.9%
threshold 0.186: F2 0.912, cancers caught 98.1%
""",
 level='advanced', refs=[
  {"title": 'User Guide: Tuning the decision threshold', "url": 'https://scikit-learn.org/stable/modules/classification_threshold.html'},
  {"title": 'metric_at_thresholds API', "url": 'https://scikit-learn.org/stable/modules/generated/sklearn.metrics.metric_at_thresholds.html'},
  {"title": 'scikit-learn 1.9 release notes', "url": 'https://scikit-learn.org/stable/whats_new/v1.9.html'}])

page("Calibrated Probabilities", "scikit-learn 1.8 (2025)",
 "Some models are over-confident: they say 99% and are wrong. Temperature scaling learns one number that softens the probabilities so they match reality.",
 ["model", "over-confident probs", "temperature scaling", "honest probs"],
 """
from sklearn.calibration import CalibratedClassifierCV
from sklearn.datasets import load_digits
from sklearn.metrics import log_loss
from sklearn.model_selection import train_test_split
from sklearn.naive_bayes import GaussianNB

X, y = load_digits(return_X_y=True)
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0, stratify=y)

raw = GaussianNB().fit(X_tr, y_tr)                  # fast, but over-confident
cal = CalibratedClassifierCV(GaussianNB(), method="temperature", cv=5).fit(X_tr, y_tr)

for name, m in [("raw", raw), ("temperature", cal)]:
    p = m.predict_proba(X_te)
    print(f"{name:>11}: accuracy {m.score(X_te, y_te):.3f}  "
          f"log loss {log_loss(y_te, p):.3f}  avg top prob {p.max(axis=1).mean():.3f}")
""", """
        raw: accuracy 0.836  log loss 3.396  avg top prob 0.987
temperature: accuracy 0.853  log loss 0.599  avg top prob 0.839
""",
 level='expert', refs=[
  {"title": 'User Guide: Probability calibration', "url": 'https://scikit-learn.org/stable/modules/calibration.html'},
  {"title": 'scikit-learn 1.8 release notes', "url": 'https://scikit-learn.org/stable/whats_new/v1.8.html'}])

page("Lasso: Sparse Models", "scikit-learn 1.8 (2025)",
 "With more features than samples, plain regression memorises noise. Lasso pushes most weights to exactly zero, and LassoCV picks the strength for you.",
 ["200 features", "LassoCV (alpha by CV)", "most weights = 0", "better test score"],
 """
import numpy as np
from sklearn.datasets import make_regression
from sklearn.linear_model import LinearRegression, LassoCV
from sklearn.model_selection import train_test_split

X, y = make_regression(n_samples=150, n_features=200, n_informative=10,
                       noise=5.0, random_state=0)     # 200 features, only 10 matter
X_tr, X_te, y_tr, y_te = train_test_split(X, y, random_state=0)

ols = LinearRegression().fit(X_tr, y_tr)
lasso = LassoCV(cv=5, random_state=0).fit(X_tr, y_tr)   # picks alpha by CV

print(f"plain linear: R2 on test {ols.score(X_te, y_te):.3f}, non-zero weights {np.count_nonzero(ols.coef_)}")
print(f"LassoCV:      R2 on test {lasso.score(X_te, y_te):.3f}, non-zero weights {np.count_nonzero(lasso.coef_)}")
print(f"chosen alpha: {lasso.alpha_:.3f}")
""", """
plain linear: R2 on test 0.615, non-zero weights 200
LassoCV:      R2 on test 0.999, non-zero weights 53
chosen alpha: 0.381
""",
 level='advanced', refs=[
  {"title": 'User Guide: Lasso', "url": 'https://scikit-learn.org/stable/modules/linear_model.html#lasso'}])

page("Maps from Distances (Classical MDS)", "scikit-learn 1.8 (2025)",
 "Give ClassicalMDS only a table of distances and it rebuilds 2-D positions that keep those distances. It is dimensionality reduction from distances.",
 ["distance table", "ClassicalMDS", "2-D points", "map"],
 """
import numpy as np
from sklearn.manifold import ClassicalMDS

# Only a table of distances (approx. straight-line km) - no coordinates!
cities = ["Delhi", "Mumbai", "Kolkata", "Chennai", "Bengaluru"]
D = np.array([[   0, 1150, 1300, 1760, 1740],
              [1150,    0, 1650, 1030,  840],
              [1300, 1650,    0, 1370, 1560],
              [1760, 1030, 1370,    0,  290],
              [1740,  840, 1560,  290,    0]])

xy = ClassicalMDS(n_components=2, metric="precomputed").fit_transform(D)
for city, (x, y) in zip(cities, xy):
    print(f"{city:>9}: ({x:7.1f}, {y:7.1f})")

rebuilt = np.linalg.norm(xy[0] - xy[1])
print(f"Delhi-Mumbai on the map: {rebuilt:.0f} km (table says 1150)")
""", """
    Delhi: (  952.0,  -448.1)
   Mumbai: ( -183.6,  -639.7)
  Kolkata: (  610.8,   806.7)
  Chennai: ( -651.6,   277.1)
Bengaluru: ( -727.7,     4.0)
Delhi-Mumbai on the map: 1152 km (table says 1150)
""",
 level='expert', refs=[
  {"title": 'User Guide: Multi-dimensional Scaling', "url": 'https://scikit-learn.org/stable/modules/manifold.html#multi-dimensional-scaling-mds'},
  {"title": 'ClassicalMDS API', "url": 'https://scikit-learn.org/stable/modules/generated/sklearn.manifold.ClassicalMDS.html'}])

page("NumPy 2.5: Descending Sorts", "NumPy 2.5 (2026)",
 "NumPy 2.5 adds descending=True to sort and argsort, so top-k is one call with no [::-1] trick. np.fix is on its way out, so use np.trunc.",
 ["scores", "argsort(descending=True)", "[:3]", "top-3"],
 """
import numpy as np

scores = np.array([0.42, 0.91, 0.13, 0.77, 0.91, 0.55])
labels = np.array(["cat", "dog", "fish", "bird", "fox", "cow"])

print(np.sort(scores, descending=True))                 # new in NumPy 2.5
top3 = np.argsort(scores, descending=True, stable=True)[:3]
print("top-3 classes:", labels[top3].tolist())

x = np.array([-2.7, -0.5, 0.5, 2.7])
print("trunc:", np.trunc(x))                            # use trunc instead of np.fix
""", """
[0.91 0.91 0.77 0.55 0.42 0.13]
top-3 classes: ['dog', 'fox', 'bird']
trunc: [-2. -0.  0.  2.]
""",
 level='expert', refs=[
  {"title": 'numpy.sort', "url": 'https://numpy.org/doc/stable/reference/generated/numpy.sort.html'},
  {"title": 'NumPy 2.5.0 release notes', "url": 'https://numpy.org/doc/stable/release/2.5.0-notes.html'}])

# order pages basic -> advanced -> expert (stable: keeps order inside a level)
LEVELS = ("basic", "advanced", "expert")
P.sort(key=lambda p: LEVELS.index(p["level"]))

BOOK = dict(slug="ai-ml", title="AI & Machine Learning Notebook", subtitle="ML with NumPy & scikit-learn 1.9",
            color="#7c3aed", accent="#22d3ee", icon="🤖", language="python", sortOrder=5, pages=P)
