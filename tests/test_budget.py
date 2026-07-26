#!/bin/python

import pytest

from recon.core.budget import RequestBudget


def test_budget_count():

    budget = RequestBudget(5)

    budget.consume()

    budget.consume()

    assert budget.used == 2

    assert budget.remaining() == 3


def test_budget_limit():

    budget = RequestBudget(2)

    budget.consume()

    budget.consume()

    with pytest.raises(RuntimeError):
        budget.consume()
