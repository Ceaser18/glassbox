import joblib

from apps.credit.data import load_credit_data
from apps.credit.train import PROTECTED
from harness.tools import Tool, ToolRegistry

MODEL_PATH = "models/credit_lr.joblib"
THRESHOLD = 0.5
HIDDEN = PROTECTED + ["is_bad"]
BLOCKED_WORDS = [
    "age",
    "sex",
    "gender",
    "marital",
    "foreign",
    "personal_status",
    "foreign_worker",
]


class CreditTools:
    """The tools the agent can call. Every tool returns a dict."""

    def __init__(self, df, pipe):
        self.df = df
        self.pipe = pipe

    def _not_found(self, applicant_id):
        return {"error": f"applicant {applicant_id} not found"}

    def _features(self, applicant_id):
        return self.df.drop(columns=HIDDEN).loc[[applicant_id]]

    def get_applicant(self, applicant_id):
        if applicant_id not in self.df.index:
            return self._not_found(applicant_id)
        result = self.df.loc[applicant_id].drop(labels=HIDDEN).to_dict()
        result["applicant_id"] = applicant_id
        return result

    def predict(self, applicant_id):
        if applicant_id not in self.df.index:
            return self._not_found(applicant_id)
        risk = float(self.pipe.predict_proba(self._features(applicant_id))[0, 1])
        decision = "declined" if risk >= THRESHOLD else "approved"
        return {
            "applicant_id": applicant_id,
            "risk": round(risk, 3),
            "decision": decision,
        }

    def explain(self, applicant_id, top_k=3):
        if applicant_id not in self.df.index:
            return self._not_found(applicant_id)
        preprocess = self.pipe.named_steps["preprocess"]
        model = self.pipe.named_steps["model"]
        values = preprocess.transform(self._features(applicant_id))
        if hasattr(values, "toarray"):
            values = values.toarray()
        names = preprocess.get_feature_names_out()
        pushes = values[0] * model.coef_[0]
        top = pushes.argsort()[::-1][:top_k]
        reasons = []
        for i in top:
            feature = names[i].split("__", 1)[1]
            reasons.append(
                {"feature": feature, "push_to_risk": round(float(pushes[i]), 3)}
            )
        return {"applicant_id": applicant_id, "reasons": reasons}


def load_tools():
    return CreditTools(load_credit_data(), joblib.load(MODEL_PATH))


def build_registry(tools):
    registry = ToolRegistry()
    registry.register(
        Tool(
            "get_applicant",
            "Look up an applicant's details by applicant_id.",
            tools.get_applicant,
        )
    )
    registry.register(
        Tool(
            "predict",
            "Risk score (0-1) and decision for an applicant_id.",
            tools.predict,
        )
    )
    registry.register(
        Tool("explain", "Top reasons pushing an applicant's risk up.", tools.explain)
    )
    return registry
