#
# SPDX-License-Identifier: MIT
# Adapted from a public MIT-licensed time-series LM framework;
# full attribution restored in the non-anonymous release.

from abc import ABC, abstractmethod


class Prompt(ABC):
    @abstractmethod
    def get_text(self):
        pass
