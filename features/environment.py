from behave.model import Scenario
from behave.runner import Context

from coupon.domain.service.discount_calculation_service import DiscountCalculationService


def before_scenario(context: Context, scenario: Scenario) -> None:
    context.discount_calculation_service = DiscountCalculationService()
