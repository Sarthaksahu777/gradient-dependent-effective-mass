from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from constraint_checks import run


if __name__ == "__main__":
    result = run(ROOT / "results" / "symbolic_constraint_checks.json")
    print("homogeneous Hessian determinant:",
          result["homogeneous"]["velocity_hessian_determinant"])
    print("generic constraint rank:",
          result["constraint_algebra"]["generic_rank"])
    print("l=1 rank at d=e:",
          result["constraint_algebra"]["l1_rank_when_d_equals_e"])
