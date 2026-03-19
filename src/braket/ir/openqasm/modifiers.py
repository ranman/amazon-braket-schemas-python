# Copyright Amazon.com Inc. or its affiliates. All Rights Reserved.
#
# Licensed under the Apache License, Version 2.0 (the "License"). You
# may not use this file except in compliance with the License. A copy of
# the License is located at
#
#     http://aws.amazon.com/apache2.0/
#
# or in the "license" file accompanying this file. This file is
# distributed on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS OF
# ANY KIND, either express or implied. See the License for the specific
# language governing permissions and limitations under the License.

from enum import Enum
from typing import Optional, Union

from pydantic import constr
from braket.schema_common.braket_base_model import BraketBaseModel


class Control(BraketBaseModel):
    name: constr(pattern=r"^ctrl$")
    max_qubits: Optional[int] = None  # None indicates no limit


class NegControl(BraketBaseModel):
    name: constr(pattern=r"^negctrl$")
    max_qubits: Optional[int] = None  # None indicates no limit


class ExponentType(str, Enum):
    INT = "int"
    FLOAT = "float"


class Power(BraketBaseModel):
    name: constr(pattern=r"^pow$")
    exponent_types: list[ExponentType]


class Inverse(BraketBaseModel):
    name: constr(pattern=r"^inv$")


Modifier = Union[Control, NegControl, Power, Inverse]
