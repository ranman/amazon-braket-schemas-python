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
# language governing permissions and limitations under the License

from __future__ import annotations

import copy
import json
from typing import Any, TypeVar

from pydantic import BaseModel

ModelT = TypeVar("ModelT", bound="BraketBaseModel")


class BraketBaseModel(BaseModel):
    """Compatibility helpers that route deprecated Pydantic V1 APIs to V2."""

    @classmethod
    def parse_obj(cls: type[ModelT], obj: Any) -> ModelT:
        return cls.model_validate(obj)

    @classmethod
    def parse_raw(
        cls: type[ModelT],
        b: str | bytes | bytearray | Any,
        *,
        content_type: str | None = None,
        encoding: str = "utf8",
        proto: str | None = None,
        allow_pickle: bool = False,
    ) -> ModelT:
        del content_type, proto, allow_pickle
        if isinstance(b, bytearray):
            b = bytes(b)
        if isinstance(b, bytes):
            return cls.model_validate_json(b.decode(encoding))
        if isinstance(b, str):
            return cls.model_validate_json(b)
        return cls.model_validate(b)

    @classmethod
    def construct(cls: type[ModelT], _fields_set: set[str] | None = None, **values: Any) -> ModelT:
        return cls.model_construct(_fields_set=_fields_set, **values)

    def dict(self, **kwargs: Any) -> dict[str, Any]:
        return self.model_dump(**kwargs)

    def json(self, **kwargs: Any) -> str:
        kwargs.pop("encoder", None)
        kwargs.pop("models_as_dict", None)
        dumps_kwargs = kwargs.pop("dumps_kwargs", None) or {}
        kwargs.update(dumps_kwargs)
        return self.model_dump_json(**kwargs)

    @classmethod
    def schema(cls, **kwargs: Any) -> dict[str, Any]:
        return cls.model_json_schema(**kwargs)

    @classmethod
    def schema_json(cls, **kwargs: Any) -> str:
        return json.dumps(cls.model_json_schema(**kwargs))

    def copy(
        self: ModelT,
        *,
        include: Any = None,
        exclude: Any = None,
        update: dict[str, Any] | None = None,
        deep: bool = False,
    ) -> ModelT:
        if include is None and exclude is None:
            return self.model_copy(update=update, deep=deep)
        data = self.model_dump(include=include, exclude=exclude, round_trip=True)
        if deep:
            data = copy.deepcopy(data)
        if update:
            data.update(update)
        return type(self).model_validate(data)
