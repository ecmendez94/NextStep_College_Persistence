import sys
from pathlib import Path
import pytest
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))


@pytest.fixture
def profile():
    return dict(re_enrolled=True, concern="I returned this term and work nights while raising a child.",
        barrier="Work/family", career="Business/management", format="Explore", learning="Independent",
        hours=10, credits=40, internet=True, san_marcos_access=False,
        budget_concern=True, wants_alternatives=True)
